# Release candidate checklist

The 40 milestones are the two batches in BATCH_PLAN.md. This is a development candidate; numbered scope is not a claim of each gate having passed. No measured engineering hours are inferred from test counts or stage names.

- Original Blood source and MIT licensing; no third-party source porting.
- All headless APIs have module design notes, limitations, and numerical conventions.
- Public API inventory is generated from the compiler; no stable compatibility promise while Blood itself is pre-alpha.
- Root workspace includes the independent example, with package dependency boundary and explicit standard I/O capability only.
- Inspect the full VM logs/checkpoint count and DEVELOPMENT_STATUS.md.
- Execute all Linux x86_64 native tests, including native filesystem test, and all native benchmarks.
- Execute Windows x86_64, Linux ARM64 and macOS ARM64 checks; record real outcomes.
- Optional terminal is an unverified native app draft. Resolve official packages, compile, launch, inspect charts and interactions on a supported graphical host before claiming support.
- Review known numerical bounds; no real-market, profitability or production execution claims.
- Publish the candidate through one consolidated commit, not twenty micro-commits; do not publish a stable release or v1.0 tag until required CI and support evidence is satisfied.

Current baseline evidence: Batch I CI run 53249091108, 240/240 VM and native tests and 49 measured benchmarks. Batch II native benchmarks and portability matrix are pending at staging. See docs/batch1-ci.md, portability.md and DEVELOPMENT_STATUS.md.
