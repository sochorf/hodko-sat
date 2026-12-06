# Hodko SAT

Local maintenance fork of [Smart Autotune Thermostat](https://github.com/Alexwijn/SAT),
combining **SAT 5.1.0** with an explicitly isolated **Hodko PI/HR** controller.
Version: **5.1.0.2**, publication authorized; installation is a separate operation.
The immediate rollback is the published **5.1.0.1** release.
Read [5.1 migration and optional handover](SAT51_ADOPTION.md).

Read [SAT5 adoption and limits](SAT5_ADOPTION.md) before reviewing this change.
Existing entries retain their controller, version10 schema, entity identities and
original-time cache. Only new native version13 entries use the upstream PID/PWM.
SAT5 features are not automatically activated for existing PI/HR installations.

The publication target is `sochorf/hodko-sat`. Publication and installation are
separate operations; preparing this tree does not publish or install it.
The existing fork publishes releases through standard Marketplace metadata.
See the [publication procedure](PUBLISHING.md) and [5.1.0.2 release notes](RELEASE_NOTES.md).

The `sat` integration domain, saved settings, entity identities and report-cache
keys remain unchanged. Existing water limits are preserved, including a saved
55 °C limit. The default for a new installation has not been raised.

## Control and observation

Ally mode evaluates original PI/HR reports, their individual age, permission and
fault state. The operating state machine owns startup, acknowledged commands,
bounded retries, CS keepalive, water limits and recovery after domestic hot water.
Original timestamps survive recovery; an MQTT PUBACK is not boiler confirmation.
One eligible room can request heat. A bad room must not block valid other rooms.

The optional shadow uses the same demand kernel as a diagnostic **proposal before
the active ramp**. It writes no boiler commands. Its independent state, history,
hysteresis and correction can differ from the active SAT. It is not a second owner.
The HA/transport adapters remain necessary; this is not an independent ESP32 controller.

## Package boundaries

The 5.1.0.2 delta preserves earned high-demand correction through the existing
bounded transport grace window in active SAT and shadow. Unobserved time never
adds correction or finishes qualification; original deadlines and safety vetoes
still apply. Normal observed evaluation is compared to the pinned 5.1.0.1 source.
Read [correction recovery and rollback](CORRECTION_RECOVERY.md).
The ramp, command transports, startup, DHW recovery, native SAT5 control and
optional handover are unchanged from 5.1.0.1. The selectable65 °C envelope and
saved/default parameters are unchanged.
The previous HA/transport adapter lives in `compat`.
The earlier 5.0.0.2 repair removes colliding HA platform imports and initializes climate
before its dependent diagnostics, including when shadow starts first.
Public HA setup/platforms route exactly one policy, leaving existing room targets,
DHW ownership and saved 55 °C unchanged. Shadow remains observation only.

The native SAT5 path includes final CS limiting, missing-return fallback and MQTT
error propagation fixes. Its other policy semantics remain distinct from Hodko.
Do not enable it for an existing boiler without a separate migration acceptance.
No upstream Sentry reporting is enabled. See the detailed source/provenance and
maintenance tradeoff in [SAT5_ADOPTION.md](SAT5_ADOPTION.md).

## Validation

Use Python 3.14.8. CI installs hash-pinned dependencies and runs socket-disabled
tests against HA 2026.10.2 (historical regression), 2026.11.2 (supported minimum),
and 2026.12.0. The latter uses the complete `hodko/requirements-ha-2026.12.lock`;
do not overlay the older ESPHome dependencies from `requirements-sat5.lock`.
Run `python scripts/run_tests.py --profile ha-2026.12.0` with that lock.
Saved options and the Marketplace minimum version remain unchanged.
For the older profiles, install the additional test-only `hodko/requirements-sat5.lock` with hash checking
after the HA lock. Run `python scripts/check_release.py` and `python scripts/run_tests.py` in that
environment. Tests cover original upstream behavior, startup, DHW return, lease
expiry, CS retry/keepalive, OFF suppression, counter wrap, original-time PI/HR
recovery, shadow isolation and the real HA Marketplace transaction code.
Cold-start regressions run each active/shadow order in a fresh interpreter,
without the legacy conftest imports, and require actual entities and automatic
HEAT intent while missing command evidence still prevents boiler enable.

The historical suite still tests the retired private membership migration in the
source project. Its 24 parametrized cases are explicitly retired here and replaced
by preservation/no-injection tests. No runtime test is silently deselected. The
Marketplace tests use synthetic installations and disabled sockets; they do not
prove live HA startup, hydraulic operation or delivery of a boiler command.

See [migration and rollback](MIGRATION.md), [upstream documentation](README.upstream.md)
and [license](LICENSE). Upstream credits and license notices are retained.
Publication of5.1.0.2 was explicitly authorized on6 December2026.
`publication_ready=true` records the release review; it does not install or
restart anything. The user-committed code passed all three hosted HA profiles
and the watcher tests. Publication requires successful branch/tag CI on the
final metadata commit and byte-for-byte comparison of its public archive.
See [publication evidence and procedure](PUBLISHING.md).


## Upstream maintenance watch

A separate GitHub Actions watcher is prepared for daily upstream releases,
development and issue/PR changes. It defaults to read-only preview and can
create deduplicated review issues after explicit activation. It cannot merge,
publish or change heating. See [setup, verification and rollback](UPSTREAM_WATCH.md).
