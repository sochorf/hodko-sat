# Publication preparation — Hodko SAT 5.0.0.3

29 November2026: **offline candidate only**, `publication_ready=false`.
The user requested preparation for commit, not publication or installation.
Destination remains `sochorf/hodko-sat`, branch `codex/hodko-sat`, domain`sat`.
MinimumHA2026.11.2 and all pinned dependency profiles remain unchanged.

## Scope and evidence

Base: published5.0.0.2, commit`0c1c442`; current branch also contains the separately
committed upstream watcher. The161-file component delta is limited to
`ally/evidence.py`, `ally/machine.py`, `ally/runtime.py`, and manifest version.
The policy inventory records the old/new hashes of the three reviewed logic files.
The other seven pinned Ally files, including kernel/control, remain unchanged.
Existing .49 golden fixtures are not regenerated; new DHW restart tests explain
and validate the intentional delta rather than silently replacing old hashes.

Use both complete pinned profiles with `scripts/run_tests.py`, socket networking
disabled. Include isolated cold starts, actual Marketplace transaction tests and
original-time source recovery. Run`python scripts/check_release.py` and review the
entire diff. Local results: **1,546 tests +69 subtests passed on HA2026.11.2**;
**1,528 +69 on historical HA2026.10.2**, one expected skip per profile.
No failures or errors. Both complete runs used disabled network sockets.
`check_release.py` passes for161 component and73 test files. No .3 hosted CI,
tag, release or public archive is claimed from local tests.

## Later authorized publication

1. Require a user-committed clean candidate, exactSHA and complete test results.
   Review the delta against5.0.0.2, including checkpoint and historical limits in
   [release notes](RELEASE_NOTES.md). Do not change the existing live limit55°C.
2. Only after publication authorization, finalize readiness metadata, recheck
   hashes/privacy and run`check_release.py --for-publication --tag 5.0.0.3`.
3. Push the reviewed branch without force; require both hosted CI profiles on
   that exact commit. Create the new annotated5.0.0.3 tag, require tag CI and
   compare every source-archive file with the exact Git tree and component hashes.
   Never replace5.0.0.2,5.0.0.1 or4.2.1.51 tags/archives.
4. Publish only within authorization; installation and restart remain a separate
   action following[MIGRATION.md](MIGRATION.md). Retain the verified full backup
   and exact5.0.0.2 archive. No direct copying into HA or configuration removal.

Local preparation does not repair an already running .2 instance, prove physical
circulation or authorize raising the return-water ceiling/window. A failed
publication gate blocks publication; a later live failure uses the agreed return.
