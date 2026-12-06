"""SAT5 package boundary: preserve the existing PI/HR controller and its schema."""
from copy import deepcopy
import hashlib
from pathlib import Path
from unittest.mock import AsyncMock, Mock

import pytest
from homeassistant.config_entries import HANDLERS, ConfigEntryDisabler
from homeassistant.exceptions import ConfigEntryError
from homeassistant.helpers import device_registry as dr, entity_registry as er
try:
    from pytest_homeassistant.common import MockConfigEntry
except ModuleNotFoundError as exc:
    if exc.name != 'pytest_homeassistant': raise
    from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components import sat
from custom_components.sat import compat
from custom_components.sat.config_flow import SatFlowHandler
from custom_components.sat.compat.config_flow import SatOptionsFlowHandler, ShadowOptionsFlow
from custom_components.sat.routing import uses_compat, assert_no_compat_owner
from custom_components.sat.water_heater import async_setup_entry as setup_dhw
from tests.const import DEFAULT_USER_DATA


def settings():
    return {
        'schema_version': 1, 'topic': 'example/ally/events',
        'enabled_entity': 'binary_sensor.heating_allowed',
        'monitor_url': 'http://gateway.invalid/api/v2/otgw/otmonitor',
        'members': {str(i): {'name': f'head_{i}', 'zone': f'room_{i}',
                           'eligible_entity': f'binary_sensor.allowed_{i}'} for i in range(13)},
        'policy': {'maximum_water': 55, 'ttl': 3900},
        'operating_limits': {'mixing_time': 60, 'dhw_recovery_timeout': 900},
        'hodko_tv2_membership': 1, 'hodko_wc_membership': 1,
    }


@pytest.mark.parametrize('kind', ['active', 'shadow_data', 'shadow_options', 'disabled', 'ignore'])
async def test_existing_entries_and_registry_survive_migration_exactly(hass, kind):
    data = dict(DEFAULT_USER_DATA, device='test-gateway')
    options = {'maximum_setpoint': 55, 'hodko_control_mode': 'ally_demand', 'hodko_ally': settings()}
    kwargs = {}
    if kind.startswith('shadow'):
        data = {'mode': 'ally_shadow', 'hodko_shadow': settings()}
        options = {'hodko_shadow': settings()} if kind == 'shadow_options' else {}
    elif kind == 'disabled':
        options = {'maximum_setpoint': 55}
        kwargs['disabled_by'] = ConfigEntryDisabler.USER
    elif kind == 'ignore':
        data = {}; options = {}; kwargs['source'] = 'ignore'
    entry = MockConfigEntry(domain='sat', version=10, minor_version=0, data=data, options=options, **kwargs)
    entry.add_to_hass(hass)
    registry = er.async_get(hass); devices = dr.async_get(hass)
    device = devices.async_get_or_create(config_entry_id=entry.entry_id, identifiers={('sat','old-name')})
    entity = registry.async_get_or_create('sensor', 'sat', 'old-unique', config_entry=entry, device_id=device.id)
    before = deepcopy((dict(entry.data), dict(entry.options), entry.version, entry.entry_id,
                       entry.disabled_by, entry.source, entity.as_partial_dict, device.identifiers))
    assert await sat.async_migrate_entry(hass, entry)
    after = (dict(entry.data), dict(entry.options), entry.version, entry.entry_id,
             entry.disabled_by, entry.source, registry.async_get(entity.entity_id).as_partial_dict,
             devices.async_get(device.id).identifiers)
    assert after == before
    assert entry.version == 10  # the installed .51 accepts the unchanged schema
    assert uses_compat(entry)


@pytest.mark.parametrize('mode,version', [('ally_demand',10), ('ally_demand',13), ('ally_shadow',10), ('ally_shadow',13)])
async def test_public_setup_never_constructs_native_control_for_hodko(hass, monkeypatch, mode, version):
    entry = MockConfigEntry(domain='sat', version=version,
        data={'mode': 'ally_shadow' if mode == 'ally_shadow' else 'mqtt_opentherm'},
        options={'hodko_control_mode':mode} if mode != 'ally_shadow' else {})
    legacy = AsyncMock(return_value=True)
    monkeypatch.setattr(compat, 'async_setup_entry', legacy)
    for name in ['SatDataUpdateCoordinatorFactory','SatHeatingControl','SatDemandControl']:
        monkeypatch.setattr(sat, name, Mock(side_effect=AssertionError('Second controller')))
    monkeypatch.setattr(sat, 'async_migrate_identifiers', AsyncMock(side_effect=AssertionError('Identity migration')))
    assert await sat.async_setup_entry(hass, entry)
    legacy.assert_awaited_once_with(hass, entry)
    add = Mock()
    await setup_dhw(hass, entry, add)
    add.assert_not_called()


def test_importing_compat_flow_does_not_replace_public_handler():
    assert HANDLERS['sat'] is SatFlowHandler
    from custom_components.sat.compat.config_flow import SatFlowHandler as LegacyFlow
    assert LegacyFlow.VERSION == 10
    assert HANDLERS['sat'] is SatFlowHandler


@pytest.mark.parametrize('shadow', [False, True])
def test_existing_options_keep_limits_ui(shadow):
    entry = MockConfigEntry(domain='sat', version=10,
        data={'mode': 'ally_shadow' if shadow else 'mqtt_opentherm'}, options={})
    flow = SatFlowHandler.async_get_options_flow(entry)
    assert isinstance(flow, ShadowOptionsFlow if shadow else SatOptionsFlowHandler)


@pytest.mark.parametrize('disabled,shadow,other_device', [(False,False,False),(True,False,False),(False,True,False),(False,False,True)])
def test_new_native_entry_cannot_take_existing_gateway(hass, disabled, shadow, other_device):
    old = MockConfigEntry(domain='sat', version=10,
        data={'device':'old-gateway', 'mode':'ally_shadow' if shadow else 'mqtt_opentherm'},
        disabled_by=ConfigEntryDisabler.USER if disabled else None)
    old.add_to_hass(hass)
    new = MockConfigEntry(domain='sat', version=13,
        data={'device':'other-gateway' if other_device else 'old-gateway','mode':'mqtt_opentherm'})
    assert not uses_compat(new)
    if not (disabled or shadow or other_device):
        with pytest.raises(ConfigEntryError): assert_no_compat_owner(hass,new)
    else: assert_no_compat_owner(hass,new)


async def test_reload_preserves_failed_unload_barrier(hass, monkeypatch):
    entry = MockConfigEntry(domain='sat',version=10,data=DEFAULT_USER_DATA)
    setup = AsyncMock()
    monkeypatch.setattr(compat,'async_unload_entry',AsyncMock(return_value=False))
    monkeypatch.setattr(compat,'async_setup_entry',setup)
    with pytest.raises(RuntimeError): await sat.async_reload_entry(hass,entry)
    setup.assert_not_called()


def test_observed_policy_matches_pinned_reference_outside_timeout_recovery():
    # Keep the independent .51 reference hashes. The 5.1.0.2 delta is explicitly
    # covered by timeout tests; ordinary observed evaluation must still match.
    import subprocess
    import sys
    import types
    from dataclasses import asdict
    from unittest.mock import patch
    from custom_components.sat.ally.control import Engine
    from custom_components.sat.ally.kernel import Policy
    from tests.test_ally_mode import frame, reading
    expected = {
        'kernel': '7d718449abb5deb1477e57bdf79b93bf3bd3ed747e6d0c24f44d83bdc5a3ed47',
        'control': 'a323da45085d78bb8d4bb2eb904da9ab4f974669e1b814cea9eeee526df7106f',
    }
    root = Path(__file__).resolve().parents[1]
    package = types.ModuleType('_pinned_ally_reference')
    package.__path__ = []
    modules = {package.__name__: package}
    for name in expected:
        modules[package.__name__ + '.' + name] = types.ModuleType(package.__name__ + '.' + name)
    with patch.dict(sys.modules, modules):
        for name, digest in expected.items():
            source = subprocess.check_output(['git', 'show',
                '3538d9e:custom_components/sat/ally/' + name + '.py'], cwd=root)
            normalized = source.replace(b'MAXIMUM_ALLOWED_WATER = 65\n',
                                        b'MAXIMUM_ALLOWED_WATER = 60\n', 1)
            assert hashlib.sha256(normalized).hexdigest() == digest
            exec(compile(source, '<pinned-' + name + '>', 'exec'), modules[package.__name__ + '.' + name].__dict__)
        policy = Policy(ttl=3900, maximum_water=65, sustained_max=8)
        current = Engine({'a': 'A'}, policy)
        baseline = modules[package.__name__ + '.control'].Engine({'a': 'A'}, policy)
        for now in range(1000, 6101, 30):
            pi = 100 if now < 4100 else 50 if now < 4300 else 15 if now < 4500 else 9
            f = frame(pi)
            f['outside'] = reading(5, now, 'otgw_report')
            f['heads']['a']['eligible'] = reading(True, now, 'policy_evaluation')
            if now > 5500:
                f['heads']['a']['heat_required'] = reading(False, now)
            enabled = now < 5900
            assert asdict(current.evaluate(deepcopy(f), now, enabled=enabled)) == asdict(
                baseline.evaluate(deepcopy(f), now, enabled=enabled))
            for attr in ('calling', 'waiting', 'sustained', 'last_time'):
                assert getattr(current.memory, attr) == getattr(baseline.memory, attr)
