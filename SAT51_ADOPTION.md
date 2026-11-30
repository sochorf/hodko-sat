# SAT 5.1 migration and optional boiler handover

Local candidate **5.1.0.1**, prepared 30 November 2026. No publication, installation,
HA restart, live MQTT publication or device-parameter changes in this work.

## Source and isolated changes

The upstream baseline is tag5.1.0 / `9c2fad9a7cdb0bf03b58fd0de4b873599e00b541`;
the prior fork is 5.0.0.3 / `0422d0d`. The 37 upstream component changes are
merged with the fork's routing, privacy and command-boundary fixes. Dependencies
remain pinned (`pyotgw==2.2.2`, `sentry-sdk==2.19.2`); no telemetry client starts.

Existing version10/PIHR/shadow entries remain on `compat` and `ally`, native
version13 entries use SAT5.1. This is a package upgrade, not a change from PI/HR
to native room PID. Native fail-safe's 10-minute window is not imported into
PI/HR. Its unavailable-window behavior does not replace the existing room/window
permissions. Shadow remains a non-writing proposal before the active ramp.

Separate selectable-limit delta: `MAXIMUM_ALLOWED_WATER` 60 → 65. The regression
normalizes only that literal before comparing the kernel with its independent
old hash. Demand/ramp engine, state machine and DHW evidence remain unchanged;
old .49 golden traces are not regenerated. Runtime changes only lifecycle
handover and omission of a DHW checkpoint once ownership has been surrendered.

## Optional wall thermostat

Advanced integration options expose `hodko_boiler_handover`:

| Value | Behavior |
|---|---|
| `disabled` (default, including existing entries) | Stop CH with a low CS; do not delegate |
| `wall_thermostat` | Only for an explicitly verified thermostat on an OTGW MQTT/serial gateway |

On an authorized release, OTGW receives `CS=0` followed by `MM=T` (serial uses
pyotgw's equivalent). CS0 clears the external water request and lets the
thermostat supply the CH bit; MMT clears the external modulation ceiling.
There is no DHW write and no embedded-SAT enable command.
[PIC command contract](https://otgw.tclcode.com/firmware.html#commands).

Native SAT uses the choice for its upstream release events (shutdown, unload,
prolonged missing inputs), then reacquires through its normal controller path.
PI/HR only hands over on orderly shutdown/unload with HEAT intent, ready startup, allowed season/global permission and no active fault
or input/transport safety block. It closes
and drains the sole writer and performs its existing safe stop first; a stop
failure prevents handover. A second lifecycle callback after successful release
sends no OFF/CS10 that would reclaim control. Explicit OFF, first-start stop,
DHW priority and a safety/communication stop do not delegate. On a subsequent
start, existing startup controls and fresh command proof still apply.

No recipient is inferred from MQTT discovery. Unsupported values/transports are
rejected before setup writes. An optional release error propagates. Success of
publishing is not proof that the physical thermostat is present or heating.
This is not a crash watchdog: a dead HA process cannot send release commands.
The installation currently has no connected Nest, so **keep disabled**.

## Future SAT in OTGW / ESP32

The separate OTGW firmware review reports beta2.0.0-beta.504, not a proven
replacement for Hodko PI/HR. Embedded SAT is an independent room controller;
CS0/MMT do not enable it. The `otgw_sat` target is deliberately rejected today,
rather than aliasing it to a wall thermostat or executing an arbitrary script.
The future adapter belongs at this explicit lifecycle/ownership boundary.

Before implementing/arming it, verify on the exact firmware and hardware:

1. One owner at a time for CH/CS/MM. Close/drain HA's writer and lease first;
   command a supported firmware ownership transition, then obtain fresh
   acknowledgement of owner, session and active policy. Sending a command or
   seeing MQTT online is insufficient. Delayed commands must not reclaim control.
2. Define what embedded SAT controls: real PI/HR aggregation with original
   timestamps, individual validity, permissions and healthy-room isolation, or
   an explicitly accepted independent fallback thermostat with its own sensor.
   Current embedded room PID is not equivalent to our demand kernel.
3. Agree max water, normal guard, DHW priority/recovery and local expiry behavior.
   A local watchdog must detect HA lease loss, not only broker connectivity.
   HA shutdown alone cannot guarantee a fallback during a crash/network partition.
4. In reverse, disarm the embedded writer, obtain fresh proof it stopped and
   pass HA's normal OFF/CS/MM startup confirmation. Clear the prior owner's DHW
   checkpoint and never reuse an ACK or renew report timestamps.
5. Test startup, HA restart/crash, loss of network, broker reconnect, TUV, stale
   reports, explicit OFF, split-brain rejection and return on a bench first.

No generic raw-command UI, automatic firmware activation or second writer is
introduced by this candidate. A future embedded handover needs a separately
reviewed adapter and live acceptance, not just selecting this wall option.

## 65 °C capability and staged settings

First installation retains saved55, margin10, correction5 and curve41/45 in the
active setup; it does not mutate shadow or issue live SH65. Future proposed pilot:
maximum65 in all three owners/views, margin5 → normal guard70, DHW ceiling80,
window900s, mixing60s, cooling180s, drop1, rise2, min-off180s, ramp2°C/min.
Correction8 is a later tuning choice, not a default. Existing validation requires
maximum + margin < DHW ceiling. Physical boiler/radiator capabilities and actual
return temperatures must be checked before the separate parameter transition.
A request limit is not a guarantee that residual water after TUV stays below it.

## Offline evidence

Final complete runs on the same component/test inventory:

| Offline HA profile | Passed | Subtests | Expected skip |
|---|---:|---:|---:|
| 2026.11.2 supported minimum | 1,738 | 69 | 1 |
| 2026.11.3 installed HA version | 1,738 | 69 | 1 |
| 2026.10.2 historical | 1,718 | 69 | 1 |

The one skip is the host-tree equality probe in a standalone fork, not a control
scenario. The independent pinned kernel/demand and golden trace checks still run.
Upstream watcher23/23. Inventory/privacy checks pass for168 component and82 test
files; only version differs in the manifest compared with .3. HA11.3 uses the
pinned local wheel overlay; CI continues to cover the two locked10.2/11.2 profiles.
No hosted CI or published candidate archive is claimed.
Tests disable network sockets and use fake transport; hardware acceptance is
still required. .3 → candidate → .3 uses actual Marketplace filesystem/storage
transactions, including interruption while downloading, unchanged config/registry
identities and independent DHW/Spook/original-time cache sentinels.
