# Hodko SAT 5.0.0.3 — DHW context across an orderly HA restart

Offline candidate, not published or installed. Builds on working **5.0.0.2**;
keeps the existing saved 55°C limit and independent DHW control.

## Change

The active PI/HR runtime saves a small one-shot local checkpoint after an orderly
HA shutdown has drained the control cycle and completed its existing stop writes.
Only an observed, **not yet started** DHW return may be saved. The next full boot
consumes the record before staging it; an integration reload cannot use it.
Identity binds it to the same entry, gateway, settings and operating limits.

The record contains original UTC times. A known end keeps its original deadline.
If the old runtime only observed DHW ON, the last original ON receipt is used as
a conservative earlier end bound; the first post-boot OFF never starts a fresh
900-second window. A fresh live ON instead establishes the ordinary live episode.

Restoration waits for the normal startup OFF/CS10 evidence and fresh water/DHW/
fault telemetry. Modulation, CH/CS confirmation, original-time PI/HR validity,
minimum OFF and water/cooling/rise guards remain mandatory. Neither ACKs nor
telemetry are restored from this checkpoint. Explicit OFF, a safety veto,
configuration mismatch, future/expired data or storage error blocks its use.

Window expiry while CH OFF/low CS is already freshly confirmed reuses that
confirmation rather than sending another OFF/CS10 solely for a changed reason.
Pending ON, stale/unconfirmed evidence and actual safety stops are not exempt.

`ally_dhw_restart_status` and `ally_dhw_diagnostics.restart_evidence` distinguish
staged/restored context from ordinary live episodes. There are no new writes to
OTGW or to storage on ordinary heating ticks, no new control owner, and no change
to room targets, shadow's demand proposal or native upstream SAT5 PID/PWM.

## Historical replay and limits

27 November 2026, Europe/Prague: archived DHW OFF at **14:33:49.906**, new runtime
14:37:05, startup OFF confirmation 14:37:53. The old runtime had not retained an
end/episode through the restart. At 14:37:55 water was79.7°C and at14:38:06 it
reached80°C, before the new runtime's minimum OFF interval elapsed. At14:48:54
it was still82.1°C, already beyond the original 900-second window. Consequently
**this fix alone does not prove a shorter 48-minute outage in that incident**.
It repairs lost context; it does not raise the80°C ceiling or extend any window.
The old runtime did not archive its last original ON receipt. Replay covers the
known end and a conservative bound from the archived ON transition separately.

A separate, explicitly simulated cooler trajectory verifies restored return,
new OFF/MM/CH/CS proof, unchanged55°C limit and successful cooling. It is not a
measurement or forecast of the real system after enabling circulation.
Already started mixing/cooling tests are deliberately not checkpointed: restart
must not create a second first-ON allowance. Abrupt power/process loss without
orderly shutdown also uses the previous normal guard. First installation from
.2 cannot retroactively create a checkpoint .2 never wrote.

## Verification and return

Run both complete socket-disabled profiles and `scripts/check_release.py`.
Original .49 golden command/state/timer fixtures are not regenerated. PI/HR
kernel and demand/ramp source hashes remain pinned; the deliberately extended
evidence/machine files have an explicit reviewed .2→.3 delta and dedicated tests.
Cold-start ordering, counter wrap, retries, source recovery and Marketplace
transaction regressions remain included. Results are recorded in PUBLISHING.md.
Offline success is not proof of live command delivery or hydraulic cooling.

No configuration migration. After separately authorized publication/installation,
use the existing Marketplace fork and [acceptance/rollback](MIGRATION.md).
Immediate return is **5.0.0.2** (161 files); older **4.2.1.51** remains available
for unchanged version10 entries. No tag or previous archive may be overwritten.
