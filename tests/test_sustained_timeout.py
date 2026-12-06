"""Bounded correction continuity; synthetic inputs around the Dec 6 archive trace.

The archive proves correction/CS/timing, not every raw OTGW response. These
replays isolate that failure and do not claim a counterfactual physical flame.
"""
from dataclasses import replace
from datetime import datetime
import pytest
from custom_components.sat.ally.kernel import Memory, Policy, Reading, Head, decide

POLICY = Policy(ttl=3900, maximum_water=65, water_warm=48.58, water_cold=48.58,
                sustained_max=8, sustained_gap=90)


def step(mem, now, *, observed=True, pi=100, hr=True, eligible=True, at=None, policy=POLICY):
    at = now if at is None else at
    heads = [Head('a', 'A', Reading(pi, at, True), Reading(hr, at, True),
                  Reading(eligible, now, True))]
    return decide(heads, Reading(5, now, True), now, 0, mem, policy,
                  corrections_observed=observed)


def earned(amount=8, now=4000):
    # Recorded correction is the initial state, not an invented restored report.
    mem = Memory()
    step(mem, now)
    mem.sustained['A'] = (now - 3600, amount)
    return mem


def test_dec6_0828_replay_keeps_6158_and_partial_correction_after_timeout():
    before = datetime.fromisoformat('2026-12-06T07:27:54.093687+00:00').timestamp()
    delays = [(datetime.fromisoformat(t).timestamp() - before) for t in (
        '2026-12-06T07:28:19.435745+00:00', '2026-12-06T07:28:27.190250+00:00',
        '2026-12-06T07:28:33.245479+00:00')]
    for correction in (8, 1.462):
        mem = earned(correction, before)
        for delay in delays:
            d = step(mem, before + delay, observed=False, at=before)
            assert d.corrections == {'A': correction}
            assert d.water == round(53.58 + correction, 2)
        # First successful bounded read, synthetic at +60s. No outage gain.
        resumed = step(mem, before + 60, at=before)
        assert resumed.corrections == {'A': correction}
        assert resumed.water <= 65
        assert mem.sustained['A'][0] == pytest.approx(before - 3600 + 60)
        next_d = step(mem, before + 90, at=before)
        assert next_d.corrections['A'] == round(min(8, correction + .1), 3)


def test_pause_does_not_finish_ten_minute_qualification():
    mem = Memory()
    for now in range(1000, 1571, 30):
        step(mem, now)
    assert mem.sustained['A'] == (1000, 0)
    for now in (1580, 1600):
        assert step(mem, now, observed=False).corrections['A'] == 0
    assert step(mem, 1630).corrections['A'] == 0
    assert mem.sustained['A'][0] == 1060
    assert step(mem, 1660).corrections['A'] == 0
    assert step(mem, 1690).corrections['A'] == .1


@pytest.mark.parametrize('gap', [10, 30, 90])
def test_repeated_cache_checks_never_extend_original_gap(gap):
    mem = earned()
    policy = replace(POLICY, sustained_gap=gap)
    for dt in (gap / 3, gap / 2, gap):
        assert step(mem, 4000 + dt, observed=False, policy=policy).corrections['A'] == 8
        assert mem.sustained_observed_at == 4000
    assert step(mem, 4000 + gap + .001, observed=False, policy=policy).corrections['A'] == 0
    assert step(mem, 4000 + gap + 1, policy=policy).corrections['A'] == 0


@pytest.mark.parametrize('override', [{'pi': None}, {'hr': False}, {'hr': None},
                                     {'eligible': False}, {'eligible': None}, {'at': 99}])
def test_negative_or_expired_room_proof_cannot_resurrect_correction(override):
    mem = earned()
    step(mem, 4010, observed=False, **override)
    assert mem.sustained.get('A', (None, 0))[1] == 0
    assert step(mem, 4020, observed=False).corrections == {'A': 0}
    assert step(mem, 4030).corrections == {'A': 0}


def test_explicit_correction_pi_age_still_expires_inside_short_gap():
    mem = earned()
    policy = replace(POLICY, sustained_pi_age=60)
    assert step(mem, 4030, observed=False, at=3990, policy=policy).corrections == {'A': 8}
    assert step(mem, 4051, observed=False, at=3990, policy=policy).corrections == {'A': 0}
    assert step(mem, 4060, at=3990, policy=policy).corrections == {'A': 0}


def test_known_low_pi_decays_but_unknown_gap_never_adds_gain():
    mem = earned()
    assert step(mem, 4030, observed=False, pi=50).corrections == {'A': 7.85}
    assert step(mem, 4060, pi=50).corrections == {'A': 7.7}


def test_no_existing_correction_or_qualification_is_created_from_cache():
    mem = Memory()
    for now in (4000, 4030, 4060):
        assert step(mem, now, observed=False).corrections == {'A': 0}
        assert mem.sustained['A'][0] is None
    step(mem, 4070)
    assert mem.sustained['A'][0] == 4070


def test_one_bad_room_does_not_erase_other_room_correction():
    mem = earned()
    mem.sustained['B'] = (400, 4)
    heads = [Head('a', 'A', Reading(None, 4000, True), Reading(True, 4000, True), Reading(True, 4020, True)),
             Head('b', 'B', Reading(99, 4000, True), Reading(True, 4000, True), Reading(True, 4020, True))]
    result = decide(heads, Reading(5, 4000, True), 4020, 0, mem, POLICY, corrections_observed=False)
    assert result.heat is True and result.degraded
    assert result.corrections == {'B': 4}
    assert 'A' not in mem.sustained


def test_disable_and_missing_weather_discard_even_frozen_correction():
    for outside, enabled in ((Reading(5, 4000, True), False), (Reading(None, 4000, True), True)):
        mem = earned()
        heads = [Head('a', 'A', Reading(100, 4000, True), Reading(True, 4000, True), Reading(True, 4010, True))]
        decide(heads, outside, 4010, 0, mem, POLICY, enabled=enabled, corrections_observed=False)
        assert mem.sustained == {}
        assert step(mem, 4020).corrections == {'A': 0}


def test_first_successful_read_after_original_gap_discards_correction():
    mem = earned()
    step(mem, 4030, observed=False)
    assert step(mem, 4090.001).corrections == {'A': 0}


def test_engine_reset_and_source_session_change_do_not_restore_correction():
    from custom_components.sat.ally.control import Engine
    from tests.test_ally_mode import frame, reading
    for reset in ('engine', 'session'):
        engine = Engine({'a': 'A'}, POLICY)
        f = frame(100)
        engine.evaluate(f, 1000)
        engine.memory.sustained['A'] = (100, 8)
        engine.evaluate(f, 1010, corrections_observed=False)
        if reset == 'engine':
            engine.reset()
        else:
            f['session_id'] = 'another-source'
        f['outside'] = reading(5, 1020, 'otgw_report')
        assert engine.evaluate(f, 1020).corrections == {'A': 0}
