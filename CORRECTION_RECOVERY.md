# Bounded correction recovery — 5.1.0.2

Publication was explicitly authorized on6 December2026. Installation, restart
or live policy changes remain outside that authorization. Immediate rollback:
**5.1.0.1**. See [publication procedure](PUBLISHING.md).

## Evidence and defect

On 2026-12-06 at 08:27:54.093687 Europe/Prague (07:27:54.093687 UTC),
SAT commanded 61.58 °C with several earned +8 °C corrections and one +1.462 °C
correction. At 08:28:19.435745, 08:28:27.190250 and 08:28:33.245479 CET,
`TimeoutError` / `telemetry_retry_holding_heat` preserved CH and the previous
command. However, `hold_verified_heat()` cleared all sustained correction before
and after demand evaluation. Shadow did the same for a missing monitor read.
The subsequent command was 53.58 °C. Flame OFF at08:28:50.177980–08:36:02.203626
CET was **not a SAT CH OFF**. The correction reset is demonstrated; this does not
prove it was the only physical reason for that burner pause.

## Deliberate change

The shared demand kernel can evaluate rooms while correction growth is paused.
It preserves earned correction and pauses the qualification clock only until the
**original last observed evaluation + configured sustained_gap** (unchanged,
up to90s). Repeated failures, new room reports and cached evaluations do not renew
that deadline. Time between the last good evaluation and the first good recovery
is excluded from qualification and gain, including the final recovery interval.
A new high demand during the gap cannot start qualification. A known low demand
still decays the correction; invalid, blocked, expired or no-demand rooms lose
it. A valid other room may continue heating independently.

Active SAT invokes this only through its existing verified-running grace path.
Telemetry freshness, 55s CS lease, original90s pending ACK deadline, one bounded
CS retry, modulation, water guards, DHW priority and room/global permissions stay
unchanged. Missing or expired evidence still stops heating. No cache confirms a
command. A successful validated cycle explicitly resumes growth. A fresh PI/HR
report during a failed write cannot resume growth by itself.

Shadow uses the same kernel rule but remains a proposal before ramp, with no
writer, command lease or ACK. Independent histories can still differ.

No new persistence, parameters, defaults or config migration. Restart, source
session reset, DHW, hard errors and disabled heating retain their existing reset
behavior. The fix is not an increase to the water curve or the saved maximum.

## Offline acceptance

The regression reproduces correction4→0 on the unmodified5.1.0.1 runtime and
passes with preservation after the fix. Tests cover the Dec6 time offsets and
recorded correction values, qualification pause, repeated failures against the
original10/30/90s gap, original report TTL and explicit PI age, low PI decay,
negative room evidence, one bad room beside a valid room, active/shadow parity,
CS retry and original ACK preservation. The replay's valid inputs and curve are
synthetic fixtures; unavailable raw HTTP responses are not invented as evidence.
The unchanged-observed trace is compared against hash-pinned5.1.0.1 source over
171 evaluations, retaining the original independent .51 reference hashes.
Existing startup, DHW restart recovery, safety, counter and keepalive regressions
remain required. Offline success is not a guarantee of physical ignition.

Full locked Python3.14.8 / HA2026.12.0 suite: **1763 passed, 1 skipped,
69 subtests**. The unchanged skip concerns a retired host preparation-copy path;
release inventory checks all168 current component files separately. The two
initial rollback-test failures were an old assertion that handover.py must be
absent after return;5.1.0.1 contains it. The corrected assertion checks the exact
prior tree, and the full suite was rerun successfully. Existing deprecation/
NotAppKey warnings remain. The subsequent code-commit CI passed all three HA profiles and watcher tests
([run47665429840](https://github.com/sochorf/hodko-sat/actions/runs/47665429840)).
Final branch/tag CI and public archive equality are separate release gates.

## Future rollout and rollback (not performed)

1. The user committed the candidate and separately authorized publication. Require
   final CI/archive verification. Keep the published5.1.0.1 release available.
2. Before any authorized install, back up SAT files and existing active/shadow
   options/cache through the normal Marketplace/HA process. Record saved limits
   and current gate/CH/CS/DHW state. Do not copy private storage into Git.
3. Install through Marketplace and restart HA only in the authorized deployment.
   Verify5.1.0.2, automatic HEAT, original PI/HR ages and command confirmations.
   Keep the saved65 °C cap, curve, +8 correction, TUV and disabled Spook unchanged.
4. Observe a naturally occurring short timeout: earned correction should stay,
   growth should pause and resume only after validation; no forced outage.
   Expiration, DHW and real vetoes must still reset/stop as appropriate.
5. On regression, reinstall5.1.0.1 through Marketplace, restart in the approved
   window and verify automatic HEAT and saved options. No manual OFF/HEAT loop
   to bypass a fault. Cache schema is unchanged; correction itself is not restored.
