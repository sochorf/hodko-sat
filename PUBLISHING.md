# Current local candidate: Hodko SAT 5.1.0.1

Prepared 30 November 2026. `publication_ready=false`; no new release or remote CI
result is claimed. User commits the migration in this repository and the related
host documentation. Publication and installation are separate authorizations.

Before publication: require clean user-committed tree, review the complete delta
against 5.0.0.3/0422d0d, rerun appropriate pinned profiles and check the component,
regression and dependency inventory. Record the final SHA. Verify upstream base
9c2fad9 and preserve .3 as the return artifact. Only then mark publication ready
in a user-reviewed readiness commit. No force push, owner rewrite or old tag edit.

On explicit publication authorization, push the reviewed branch; require both CI
regression profiles and watcher tests on that exact SHA. Create only tag 5.1.0.1,
require tag CI/publication guard and compare every extracted source-archive byte
with the tagged tree before publishing RELEASE_NOTES.md. Recheck the public
archive afterward. Deploy only through the separate 55 °C-first MIGRATION.md.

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
