# 5.1.0.2 — bounded high-demand correction recovery

- Preserve already-earned correction during a short tolerated transport failure
  in active PI/HR SAT and diagnostic shadow. No correction growth or qualification
  credit for unobserved time, and no renewal of the original gap/report deadlines.
- Recheck each room; invalid/expired/off demands still discard its correction.
  Safety guards, ACK/CS deadlines, bounded retry, DHW and startup are unchanged.
- Keep saved settings,65 °C envelope, native SAT5 logic and optional handover.
  Roll back to5.1.0.1 through Marketplace; no schema migration is required.
- Add historical failure-shape and cross-layer regressions, pinned-reference
  comparison for ordinary observed behavior, and real offline Marketplace return
  to5.1.0.1 with65 °C configuration preservation.

Offline HA2026.12.0:1763 passed,1 historical skip,69 subtests. The committed
code passed hosted CI for HA2026.10.2,2026.11.2 and2026.12.0 plus watcher tests.
Publication does not claim a live deployment or hydraulic acceptance.

See [evidence, acceptance and deployment limits](CORRECTION_RECOVERY.md).
Installation through Marketplace and any HA restart require separate approval.

---

# Hodko SAT 5.1.0.1

Changes relative to 5.0.0.3, which remains the immediate return release.
Existing Hodko PI/HR settings are retained; first installation stays at 55 °C with
wall-thermostat handover disabled. Publication is separate from installation.

## Changes

- Adopt upstream [SAT 5.1.0 SafeHarbor](https://github.com/Alexwijn/SAT/releases/tag/5.1.0),
  commit `9c2fad9a7cdb0bf03b58fd0de4b873599e00b541`, for the native SAT path:
  input fail-safe, live MQTT availability, room-temperature fallback, repair
  diagnostics, lifecycle cleanup and PID/PWM fixes. No unmerged PRs are included.
- Existing PI/HR and shadow keep the compatibility route, entry version10,
  identifiers, report provenance, command confirmation, keepalive and retries.
  The 5.0.0.3 operating machine and DHW restart evidence are unchanged.
- Make wall-thermostat handover explicit and **disabled by default**. Native SAT
  uses the option on release; PI/HR uses it only for orderly shutdown/unload with
  HEAT intent, after stopping its writer. Explicit OFF and safety stops retain
  OFF/CS10. Handover never changes DHW or enables embedded SAT. A successful
  handover invalidates the old owner's DHW checkpoint. PUBACK is not proof of
  heating by the recipient. See [ownership contract](SAT51_ADOPTION.md).
- Separately expand the PI/HR/shadow configurable maximum to **65 °C**. Existing
  55 °C, correction5, curve and safety timers remain unchanged. This is capability,
  not activation. A later 65 °C pilot must coordinate SAT, shadow and OTGW.
- Preserve final native CS clamping and MQTT exception propagation. Missing or
  nonpositive native return-water values use valid flow fallback; neither 0 nor
  an unknown value is treated as a useful radiator-water reference.
- Preserve disabled external Sentry reporting and pinned device dependencies.

## Verification and limits

Offline tests cover default-off lifecycle behavior, optional release/NoACK,
manual OFF, cold starts in all active/shadow orders, historical fault replays,
DHW restart provenance, selected 55/60/65 caps, 70/80 guard boundaries and actual
Marketplace update/return transactions with the genuine 5.0.0.3 tree. Exact final
results: 1,738 passed + 69 subtests on each HA 2026.11.2/11.3, 1,718 + 69 on
historical HA 2026.10.2, one explained skip per profile, and 23 watcher tests.
See SAT51_ADOPTION.md and PUBLISHING.md for the exact tested commit and limits.
No live transport, physical wall thermostat, embedded SAT, burner or hydraulics
were tested in this preparation. The new native PID/PWM policy is not enabled
for an existing Hodko PI/HR entry.

## Installation / return

After separately authorized publication, back up HA and use the existing
Marketplace repository; first acceptance remains at **55 °C with handover disabled**. Do not uninstall
SAT or shadow. Keep 5.0.0.3 available. Before downgrading after a future 65 °C
pilot, restore the reviewed 55 °C settings in SAT/shadow/OTGW and disable handover.
See [staged procedure](MIGRATION.md). Heating and DHW are not changed by this work.
