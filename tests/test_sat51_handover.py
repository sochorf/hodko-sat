"""Optional release uses real controller lifecycle, never a second live owner."""
import asyncio
from unittest.mock import AsyncMock

import pytest
from homeassistant.components.climate import HVACMode
from custom_components.sat.handover import CONF_HANDOVER, Handover, handover_mode
from custom_components.sat.compat.coordinator import DeviceState
from tests.test_hodko_runtime import PARAMETERS


def test_handover_is_explicit_and_embedded_sat_is_not_a_wall_thermostat():
    assert handover_mode({}, "mqtt_opentherm") == Handover.DISABLED
    assert handover_mode({CONF_HANDOVER: "wall_thermostat"}, "mqtt_opentherm") == Handover.WALL_THERMOSTAT
    for transport, mode in [("mqtt_ems", "wall_thermostat"), ("mqtt_opentherm", "otgw_sat"), ("mqtt_opentherm", True)]:
        with pytest.raises(ValueError):
            handover_mode({CONF_HANDOVER: mode}, transport)


@pytest.mark.parametrize("domains,data,options,config", PARAMETERS)
@pytest.mark.parametrize("enabled,heat", [(False, True), (True, True), (True, False)])
async def test_real_compat_lifecycle_opt_in_and_operator_off(climate, coordinator, enabled, heat):
    c = climate
    c.schedule_control_heating_loop = lambda *a, **kw: None
    c._handover_mode = Handover.WALL_THERMOSTAT if enabled else Handover.DISABLED
    c._hvac_mode = HVACMode.HEAT if heat else HVACMode.OFF
    calls = []
    coordinator.async_set_heater_state = AsyncMock(side_effect=lambda v: calls.append(("CH", v)))
    coordinator.async_set_control_setpoint = AsyncMock(side_effect=lambda v: calls.append(("CS", v)))
    coordinator.async_handover_to_thermostat = AsyncMock(side_effect=lambda: calls.append(("handover",)))
    await c.async_close_control()
    assert calls[:2] == [("CH", DeviceState.OFF), ("CS", 10)]
    assert (calls[-1] == ("handover",)) == (enabled and heat)
    before = list(calls)
    if enabled and heat:
        await c.async_close_control()
        assert calls == before  # unload after HA stop cannot reclaim the boiler


@pytest.mark.parametrize("domains,data,options,config", PARAMETERS)
async def test_failed_stop_never_hands_over(climate, coordinator):
    climate._handover_mode = Handover.WALL_THERMOSTAT
    climate._hvac_mode = HVACMode.HEAT
    coordinator.async_set_heater_state = AsyncMock(side_effect=TimeoutError)
    coordinator.async_set_control_setpoint = AsyncMock()
    coordinator.async_handover_to_thermostat = AsyncMock()
    with pytest.raises(TimeoutError):
        await climate.async_close_control()
    coordinator.async_set_control_setpoint.assert_awaited_once_with(10)
    coordinator.async_handover_to_thermostat.assert_not_awaited()
    assert not climate._handover_complete


@pytest.mark.parametrize("domains,data,options,config", PARAMETERS)
async def test_manual_off_and_start_stop_never_hands_over(climate, coordinator):
    climate.schedule_control_heating_loop = lambda *a, **kw: None
    climate._handover_mode = Handover.WALL_THERMOSTAT
    coordinator.async_handover_to_thermostat = AsyncMock()
    await climate._async_shutdown()  # startup uses this exact safe-stop path
    await climate.async_set_hvac_mode(HVACMode.OFF)
    coordinator.async_handover_to_thermostat.assert_not_awaited()


async def test_native_disabled_stops_instead_of_releasing(hass, monkeypatch):
    from custom_components.sat.coordinator.mqtt.opentherm import SatOpenThermMqttCoordinator
    from tests.upstream.const import make_config
    k = SatOpenThermMqttCoordinator(hass, make_config(data={"mode": "mqtt_opentherm", "device": "test", "mqtt_topic": "OTGW"}))
    k._publish_command = AsyncMock()
    k._mark_online()
    await k.async_release()
    values = [c.args[0] for c in k._publish_command.await_args_list]
    assert values[0] == "CS=10.0" and values[-1] == "CH=0"
    assert "CS=0" not in values and "MM=T" not in values


@pytest.mark.parametrize("fail_at", [0, 1])
async def test_optional_mqtt_release_propagates_noack(hass, monkeypatch, fail_at):
    from custom_components.sat.coordinator.mqtt.opentherm import SatOpenThermMqttCoordinator
    from tests.upstream.const import make_config
    k = SatOpenThermMqttCoordinator(hass, make_config(data={"mode": "mqtt_opentherm", "device": "test", "mqtt_topic": "OTGW"}, options={CONF_HANDOVER: "wall_thermostat"}))
    publish = AsyncMock(side_effect=([TimeoutError()] if fail_at == 0 else [None, TimeoutError()]))
    monkeypatch.setattr("custom_components.sat.coordinator.mqtt.mqtt.async_publish", publish)
    monkeypatch.setattr("custom_components.sat.coordinator.mqtt.asyncio.sleep", AsyncMock())
    k._mark_online()
    with pytest.raises(TimeoutError):
        await k.async_release()
    assert not k.released
    assert len(publish.await_args_list) == fail_at + 1


@pytest.mark.parametrize("native", [True, False])
async def test_handover_option_is_available_but_disabled_by_default(hass, native):
    from tests.upstream.conftest import MockConfigEntry
    from custom_components.sat import config_flow
    from custom_components.sat.compat import config_flow as compat_flow
    cls = config_flow.SatOptionsFlowHandler if native else compat_flow.SatOptionsFlowHandler
    entry = MockConfigEntry(domain="sat", data={"mode":"mqtt_opentherm", "name":"Test"}, options={})
    flow = cls(entry);flow.hass = hass
    result = await flow.async_step_advanced()
    field = next(k for k in result["data_schema"].schema if str(k) == CONF_HANDOVER)
    assert field.default() == Handover.DISABLED
