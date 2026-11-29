# Controlled update and return — 5.0.0.2 ↔ 5.0.0.3

Preparation only. Publication is not authorization to install, restart or change
live control. Marketplace remains the sole owner of `sochorf/hodko-sat`, domain
`sat`. Do not repeat owner repair, remove configurations, deploy SAT from the host
configuration Git repository or create another controller for the same boiler.

## DHW restart candidate .3

Only the active PI/HR path adds a one-shot local checkpoint on an orderly HA stop.
It retains an unstarted observed DHW episode and its original UTC times. An
already started mixing/cooling test, unexpected process loss, configuration
mismatch, expired/future record or failed storage falls back to the normal guard.
Integration reloads and explicit OFF do not restore the exception. No cached
command, telemetry, modulation or boiler ACK is trusted after restart.

The first installation from .2 cannot retroactively produce a checkpoint that
.2 never saved. Test the next **separately agreed ordinary restart** during a
naturally observed, unstarted DHW return; do not force DHW or a restart merely
as part of this preparation. The .2 startup repair remains included.

## Before a separately authorized installation

1. Verify the published 5.0.0.3 tag, exact commit, both hosted CI profiles and
   complete source archive using [PUBLISHING.md](PUBLISHING.md). Require supported
   HA ≥2026.11.2. Record the actual installed version and file inventory afresh.
2. Take and verify a fresh full HA backup, including current SAT files,
   entries/registries, Marketplace records and original-time report cache.
   Include `sat_ally_dhw_<entry_id>` if it exists; never edit or forge its contents.
   Store private backup material outside Git. Record entry IDs and versions,
   disabled/ignored entries, active/shadow settings, member list, transport,
   heating-season/global permission and original report timestamps.
3. Preserve the known 4.2.1.51 archive and its 80-file inventory from commit
   `d96348f2a3419baf841c3ce5ddb4bfcb6213ab78`. Do not rely solely on the older
   backup taken before the original ownership migration.
4. Record 55 °C in SAT, shadow and OTGW, current room targets, independent DHW
   permission/schedule and disabled Spook. This update must not change them.
   Record recent MQTT/command-error counters and CH state for comparison.

## Installation and startup acceptance

1. Use the normal Marketplace version update in the existing fork, followed by
   the one separately agreed HA restart. No Z2M/OTGW restart, telemetry transport
   switch, manual parameter rewrite or routine manual OFF/HEAT is required.
   A HA restart is a service interruption; uninterrupted heat is not guaranteed.
2. Verify loaded version **5.0.0.3** and all **161** component hashes, including
   `compat`. Compare entries/registries/options to the fresh backup: existing
   version10 entries, identities and saved members must remain unchanged.
   No new native controller or water-heater writer may own these entries.
   Require actual climate, sensor, number (if supported) and binary-sensor
   entities and both shadow sensors, not merely config-entry status loaded.
   Reject any platform setup error or unavailable SAT/shadow.
3. Verify automatic HEAT with season/global enabled, startup_ready and no fault.
   Check original PI/HR timestamps and remaining validity in active SAT and
   shadow. One eligible demanding zone suffices; do not wait for all heads.
   Restored data is not a new report and must not acquire a newer source time.
4. Check the startup sequence with fresh OFF/CS10, modulation and CH ON/CS
   confirmations. MQTT PUBACK alone is insufficient. Observe CS ≤55, CH enable,
   actual CH status, flame, supply and return temperatures separately. Evaluate
   startup within 10 minutes of valid inputs without a DHW block; diagnose
   concrete blockers instead of repeatedly issuing HEAT.
5. For 30–45 minutes inspect CH continuity, CS keepalive/ACK deadlines, new NoACK,
   counter/session errors, redundant OFF/CS10 and fresh room reports. A change
   of demand must not by itself replay the startup sequence. Compare shadow's
   proposal before the ramp using matching source times/history, not only CS.
6. Observe a natural DHW cycle and return/mixing within the existing configured
   windows. Do not force a cycle; if none occurs, record return as untested.
   Hot residual water is different from the CS request limit. Do not claim
   continuous monitoring from isolated samples; use history for intervening events.

A fault, loss of preserved configuration, second writer, CS above55 or persistent
startup/return failure requires a concrete diagnosis and the agreed rollback.
This document does not independently authorize a new live command or safety bypass.

## DHW restart acceptance

Record `ally_dhw_restart_status`, `ally_dhw_diagnostics.restart_evidence`, the
original DHW end (or conservative last-ON bound), original report times, stop
and ACK times. A restored record is staged until fresh fault/water/DHW evidence
and the normal startup sequence pass. The 180s minimum OFF, 80°C return ceiling,
900s end window, 60s mixing and 180s cooling/drop/rise protections are unchanged.
Use the actual saved settings, not these example defaults, for live acceptance.
Window expiry with fresh confirmed CH OFF/CS10 must not create a redundant
stop transaction. Pending ON, stale evidence and safety stops must still stop.

The 27 November replay does **not** demonstrate that .3 would eliminate the full
48-minute outage: measured water reached80 before minimum OFF ended and stayed
above80 past the original return window. A separate simulated cooled trajectory
proves restoration and fresh confirmation, not the building's thermal response.

## Return to 5.0.0.2

Offline verification on 29 November 2026 used the actual Marketplace transaction
with the exact .2 commit `0c1c44206f6d613b8cec14b9203152b2e998784a` and .3 code
commit `9a01a476bbd7dc3e129ce59e45eeed11688c8a2e`. Successful update/downgrade and
interrupted-download recovery both restored all 161 .2 files, installed-version
metadata and preserved configuration/cache sentinels. The public .2 ZIP matched
all 271 tracked files; artifact details are in [PUBLISHING.md](PUBLISHING.md).
This is not a live full-backup restore or proof that .2 avoids hot-water waiting.

After explicit rollback approval, reinstall **5.0.0.2** through the same
Marketplace repository and perform the agreed restart. Verify all161 exact files,
unchanged version10 entries, PI/HR timestamps, saved55°C, TUV and disabled Spook.
The .2 code ignores the new optional checkpoint. Do not copy it into telemetry or
command-confirmation caches. Return uses the previous normal water guard, so it
also restores the known DHW/restart limitation. Keep the verified full backup.
A later .3 start consumes/discards any stale checkpoint before considering it.

## Older fallback to 4.2.1.51

- With rollback explicitly authorized, select/reinstall **4.2.1.51** through the
  same Marketplace repository. No integration uninstall, owner repair, Git
  handoff or manual rewriting of registries is needed for unchanged version10
  entries. Verify **all 80 old component files**, with no leftover `compat` or
  other files introduced by 5.0.0.1, before the agreed HA restart.
- Recheck loaded 4.2.1.51, original entries/settings/cache, automatic HEAT,
  original-time demand, command ACK and real CH/flame; preserve 55, DHW and Spook.
  Repeat continuity and natural-DHW-return acceptance as applicable.
- If update/downgrade fails partway, inspect Marketplace's transaction rollback
  and full file hashes before restarting. Never accept a mixed component tree.
- New native version13 entries cannot be loaded by .51. If such entries were
  created, or settings/registries changed beyond this migration, restore the
  corresponding verified pre-update backup instead of assuming a code-only
  downgrade reverses them. Do not restore old command confirmation as fresh proof.

Offline tests use HA 2026.11.2's actual Marketplace transaction code and the genuine
4.2.1.51 tree. They cover failed-install recovery, old-file restoration and
entry/registry preservation. They do not prove physical heat delivery or a full
live backup restore. The historical first-ownership migration is recorded in the
[old version](https://github.com/sochorf/hodko-sat/blob/4.2.1.51/MIGRATION.md);
it is not the procedure for this subsequent update.
