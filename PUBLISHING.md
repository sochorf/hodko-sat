# Publication — Hodko SAT 5.1.0.2

Publication explicitly authorized6 December2026. This includes the necessary
metadata commit, branch/tag push and stable GitHub release. **No installation,
HA restart or live control/parameter changes.** Immediate rollback5.1.0.1
preserves the saved65 °C envelope; do not use the older .3 procedure below for
this rollout.

## Reviewed source and gates

User code commit: `cd6f46468844dc9b4d1c2b5e0f9fbebeec85ac6e`.
Host context commit: `b23d1b4`; subsequent read-only verification `9d5ad76`.
Final publication metadata must retain these exact Git trees:

- `custom_components/sat`: `666d0096d2848e40fd5698c28fdebd86003a02b0` (168 files).
- `tests`: `31fe890a7c7ee2389db9e265cde8ee370fd58d3f`.

Local HA2026.12.0:1763 passed,1 expected historical host-copy skip,69 subtests.
[Hosted code CI47665429840](https://github.com/sochorf/hodko-sat/actions/runs/47665429840)
passed historical HA2026.10.2, supported HA2026.11.2, HA2026.12.0 and watcher
jobs. The component/regression hashes and privacy guard passed. No code,
settings, dependency or regression changes are part of the publication metadata.

## Publication sequence

1. Review and commit only release metadata/docs; verify the exact trees above,
   clean state, `scripts/check_release.py --for-publication --tag 5.1.0.2`,
   and absent5.1.0.2 tag/release.
2. Push `codex/hodko-sat` without force. Require all four CI jobs successful on
   the final SHA. Record the branch run in the host project's status.
3. Create and push a new annotated5.1.0.2 tag pointing to that SHA. Require tag
   CI, including the publication guard, then compare every source-archive file
   byte for byte with the tagged Git tree, including all168 component files.
4. Publish one stable release5.1.0.2 with the top5.1.0.2 section of
   RELEASE_NOTES.md. Preserve older releases/tags. Re-read release/tag and verify
   the source archive again. Do not retry a release write without checking
   whether the first request succeeded.
5. Record release URL, final SHA, CI run IDs and archive equality. No HA install.

## Rollback and current heating

Return release: [5.1.0.1](https://github.com/sochorf/hodko-sat/releases/tag/5.1.0.1),
commit `7e3fc815b08e0d62c0cad29bcf23404cb2e06ff0`. Reinstall through Marketplace
only during a separately approved deployment. Offline actual Marketplace tests
cover complete return and interrupted downloads while preserving65 °C settings,
entries/registries and original-time report/DHW caches. Correction is not
persisted across restart. Keep automatic DHW active and Spook disabled.
The current curve and saved limits are not changed by this release.

---

## Historical 5.1.0.1 publication preparation

# Publication preparation — Hodko SAT 5.1.0.1

Verified 30 November 2026. **Locally prepared for publication; not published or
installed.** The tested code is user commit
`19a91d0335780c61da9098b8ba8ee42cb3c90690`; initial host documentation is
`819568e`, with the commit-verification record at `24cf743`.
The user commits this readiness metadata/documentation before publication.
`publication_ready=true` records the completed local technical review only;
it does not authorize a push, tag, release, installation, restart or live command.

Destination: `sochorf/hodko-sat`, branch `codex/hodko-sat`, domain `sat`.
Upstream base: SAT 5.1.0 / `9c2fad9a7cdb0bf03b58fd0de4b873599e00b541`.
Immediate return: published 5.0.0.3 / `0422d0d746b49ca57ad1567bf54ec4a6c9a80951`.

## Exact tested scope

The final publication commit must retain these Git trees from the tested code:

- `custom_components/sat`: `7f17492a35fdde878cc83a1ed11da5bced3abaf7` (168 files).
- `tests`: `7846867f55065a93b8f750a4eb5f1d1945b3a1be` (82 files).

Only reviewed publication metadata/documentation may follow the code commit.
Dependencies, minimum supported HA 2026.11.2, original-time PI/HR, entry version 10,
non-writing shadow, command evidence, keepalive and the .3 operating machine
remain preserved. The kernel only extends the selectable ceiling to 65 °C; it does
not change saved 55 °C, correction 5, the curve or safety timers. Handover stays
disabled unless explicitly configured for an independently verified recipient.
See [full adoption scope and limitations](SAT51_ADOPTION.md).

## Completed checks on the committed code

Fresh clean detached checkout of the exact commit, network sockets disabled:

- HA 2026.11.2: **1,738 passed + 69 subtests**, one expected skip.
- HA 2026.11.3: **1,738 passed + 69 subtests**, one expected skip.
- Historical HA 2026.10.2: **1,718 passed + 69 subtests**, one expected skip.
- Upstream watcher: **23 passed**, mocked API, no remote issue writes.
- Full component/regression inventory, privacy checks and pinned dependencies
  verified. The skip is only the standalone-fork/host-tree equality probe.
- Actual Marketplace .3 → candidate → .3 and interrupted-download regressions
  preserve entries, registries, report times and independent DHW/Spook settings.
- A local archive of the code commit matches all **293 tracked files**. It is
  not the final release archive: the readiness commit changes documentation and
  metadata, so the final tagged archive must be compared again.

Local evidence is in the host project's ignored `sat510-final-20261130` audit
directory. HA 2026.11.3 uses the pinned local wheel overlay; hosted CI remains the two
locked baseline/11.2 profiles plus watcher tests. No hosted success, live HA
startup, physical thermostat handover or hydraulic behavior is claimed here.

## Return artifact and remote state

Read-only GitHub verification at **30 November 2026 11:49:11 Europe/Prague**:
remote branch remains at `0422d0d`; tag/release 5.1.0.1 are absent. The .3 release
and resolved tag point to the immediate-return commit above. All **276** public
archive files, including all **161** component files, match that Git tree byte
for byte. Saved ZIP SHA-256:
`a1219a4874dba756b0319eeeb08cc4107b85b5e1f711b7fc7362ad12a4c3aa0f`.
[Return release](https://github.com/sochorf/hodko-sat/releases/tag/5.0.0.3).
ZIP packaging may change; compare extracted bytes, not only the container hash.

## Publication sequence — only after explicit authorization

1. Require the user-committed readiness changes and clean tree. Record the final
   SHA; require ancestry from `19a91d0`, the exact component/test trees above and
   only reviewed metadata/documentation after the tested code. Recheck remote
   state, absent 5.1.0.1 tag/release and available .3 return artifact.
2. Run `python scripts/check_release.py --for-publication --tag 5.1.0.1`.
   Push the reviewed branch without force. Require successful hosted CI on that
   exact SHA: both regression profiles and the upstream-watcher test job.
3. Create/push only the new annotated `5.1.0.1` tag on the final SHA. Require tag
   CI, including the publication check, and compare every source-archive byte and
   the component inventory to the tagged tree. Any mismatch blocks publication.
4. Publish a standard stable release using the reviewed RELEASE_NOTES.md. Keep
   older tags/releases unchanged. Re-read the release/tag and verify its archive.
5. Report final SHA, public release, CI and archive evidence. Do not install.
   The separate [migration procedure](MIGRATION.md) requires a fresh verified HA
   backup and first startup/continuity/DHW acceptance at 55 °C with handover disabled.

## Return boundary

At the initial 55 °C stage, use the existing Marketplace entry to return to .3 after
separate authorization; do not uninstall SAT/shadow or reset report ages. Before
a return after a future 65 °C pilot, restore SAT/shadow/OTGW to 55 °C, margin 10, correction 5
and disabled handover: .3 rejects maxima above 60 °C. Offline transaction tests are
not a live backup-restore test. Heating, automatic DHW and disabled Spook remain
untouched throughout this publication preparation.

## Historical 5.0.0.3 publication review

The following records the prior release preparation, not current readiness.

# Publication preparation — Hodko SAT 5.0.0.3

Verified 29 November 2026. **Prepared for publication; not published or installed.**
The user committed the repair at `9a01a476bbd7dc3e129ce59e45eeed11688c8a2e`.
The associated host documentation is committed at
`c7de699f1356397ca5bb5231b4ff2df3503f9362`.
`publication_ready=true` records the completed local technical review only;
it does not authorize a push, tag, release, installation, restart or live command.
The user commits this final readiness metadata/documentation before publication.

Destination: `sochorf/hodko-sat`, branch `codex/hodko-sat`, domain `sat`.
Keep HA minimum 2026.11.2, upstream SAT 5.0.0 and all pinned dependency profiles.
Upstream 5.1.0 is deliberately excluded from this release.

## Exact component scope

Base: published **5.0.0.2**, commit `0c1c44206f6d613b8cec14b9203152b2e998784a`.
The 161-file component changes only `ally/evidence.py`, `ally/machine.py`,
`ally/runtime.py` and the manifest version. The other **157 files are identical**.
Verified component Git tree: `f9927dd25afedd7b4473ac41dc7166f0279b7ce5`.
The final publication commit must retain this tree. Component/test inventories,
PI/HR kernel, demand/ramp parameters and existing .49 golden fixtures stay pinned.
The source archive also includes the separately committed upstream watcher;
that watcher is not installed as part of the HA component.

The checkpoint preserves only an unstarted observed DHW episode and its original
time through an orderly HA stop. No cached ACK, new command owner or temperature
limit change. See [release notes](RELEASE_NOTES.md) for the 27 November replay:
the historical water exceeded the existing ceiling/window, so this fix alone
**does not establish that the entire 48-minute interruption would disappear**.
First installation from .2 cannot recover a checkpoint that .2 never created.

## Completed local checks on the committed code

Clean detached checkout of the exact repair commit; both complete pinned profiles
used `scripts/run_tests.py` with network sockets disabled:

- HA 2026.11.2: **1,546 passed + 69 subtests**, one expected skip.
- Historical HA 2026.10.2: **1,528 passed + 69 subtests**, one expected skip.
- Upstream watcher: **23 passed** with mocked API; no issue or release writes.
- Additional local actual-Marketplace transaction checks: **2 passed** against
  the genuine .2 and .3 Git trees. Successful .2 → .3 → .2 restores every one of
  the 161 old files and preserves entries, registry identities, 55°C, report-cache
  and independent-config sentinels. A simulated interrupted .3 download restores
  the prior .2 installation and its installed-version record. This is offline
  filesystem/configuration verification, not live hydraulic or backup restoration.
- `check_release.py` verifies all 161 component and 73 regression files, public
  metadata, dependency identity and its privacy-pattern checks.
- A local code-commit ZIP matched all **276 tracked files**. This is not the final
  published ZIP: readiness/docs add a later commit and must be checked again.

Local evidence is retained in the host project's ignored `sat503-final-20261129`
audit directory. The supplementary rollback harness is an audit artifact, not a
new installed file or an additional upstream regression suite.

## Verified return artifact and remote state

At **29 November 2026 16:11:34 Europe/Prague**, read-only GitHub checks found the
remote branch at `edb67fb2e0ada7929d5b1655a823f648cf495562`; .3 tag/release absent.
The existing [5.0.0.2 release](https://github.com/sochorf/hodko-sat/releases/tag/5.0.0.2)
resolves to `0c1c44206f6d613b8cec14b9203152b2e998784a`.
All **271** public archive files, including all **161** component files, matched
that Git tree byte for byte. The downloaded audit ZIP SHA-256 is
`95356bada15245c61cddfd3eb004c78cf8a8d8ed5f7014275b14583f90a72477`.
A newly generated ZIP may differ in packaging; compare extracted file bytes/tree,
not only ZIP hashes. Preserve the old tag/release unchanged.

## Publication sequence — only after explicit authorization

1. Require the user-committed readiness changes and a clean tree. Record the final
   SHA; verify it descends from `9a01a47`, its component tree is the value above,
   and only reviewed metadata/documentation followed the tested code. Recheck
   remote branch, absent .3 tag/release and available .2 return artifact.
2. Run `python scripts/check_release.py --for-publication --tag 5.0.0.3`.
   Push only the reviewed branch, without force. Require successful hosted CI on
   that exact SHA: both regression profiles and the upstream-watcher test job.
   No hosted success for .3 is claimed by this local preparation.
3. Create/push only the new annotated `5.0.0.3` tag on that exact final SHA. Require
   tag CI, including the publication gate, and compare every source-archive file
   and the component inventory against that commit. Any mismatch blocks release.
4. Publish a standard stable release `5.0.0.3` using the reviewed RELEASE_NOTES.md.
   Do not change older tags, force-push, merge upstream 5.1 or install the update.
   Re-read the release/tag and verify the final archive after publication.
5. Report the public release, final SHA, CI links and archive evidence. A separate
   authorized update follows [MIGRATION.md](MIGRATION.md): fresh full HA backup,
   existing Marketplace fork, agreed restart and live startup/continuity/DHW checks.

## Return boundary

After separately authorized installation, **5.0.0.2** is the immediate return via
that same Marketplace repository and an agreed HA restart. Preserve existing
entries, original PI/HR times, 55°C, independent DHW and disabled Spook. The .2
code ignores the .3 checkpoint and restores the known normal-water-guard/restart
limitation. Do not uninstall SAT/shadow or edit caches to manufacture fresh proof.
The downloaded source archive does not replace a fresh full private HA backup.
An incomplete install requires full-file verification before any restart;
[the detailed return procedure](MIGRATION.md#return-to-5002) remains mandatory.
