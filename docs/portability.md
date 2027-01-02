# Portability and distribution

The root workspace pins Blood 0.0.28. The package uses only standard Blood functionality and does not depend on Python, network services or external numerical packages. The separate research example consumes the package with an explicit local dependency and has an independent VM test. Native builds require the compiler toolchain, system linker and SDK on each platform.

The official v0.0.28 release metadata lists Linux x86_64, Linux ARM64, Windows x86_64 and macOS ARM64 binaries plus SHA256SUMS.txt: https://github.com/anomalyco/blood/releases/tag/v0.0.28. Download the matching archive and verify its checksum before extraction. The CI matrix pins the release and verifies every downloaded archive. CI jobs select supported runner labels from https://docs.github.com/en/actions/reference/runners/github-hosted-runners.

Batch I Linux x86_64 passed native tests and native benchmarks (see batch1-ci.md). The local Windows environment can run the VM but lacks the Windows SDK/MSVC import libraries needed for the native linker; WSL was inaccessible. The new platform matrix is a validation plan until runs have actually succeeded. No Windows ARM64, Intel macOS or other platform compatibility is asserted.

From the workspace root:
- blood check
- blood test --engine vm --skip-tag native-only --timeout 30
- blood test --engine native --timeout 30
- blood bench --samples 3

The VM omits the tagged native-only MemFs integration test because its host effects are unavailable in the VM. Native tests include it. Compare benchmarks only within equivalent compiler, hardware, input sizes and sample settings. The dependency-free root workspace does not include the optional native terminal; the terminal requires separate explicit opt-in and the official UI packages.

The package release candidate is 1.0.0-rc.1, not a stable release. No production trading, live orders, network feed, financial guarantee or platform support assertion is implied.

The separate optional terminal build workflow targets macOS ARM64; upstream UI documentation requires Xcode Command Line Tools 16.3 or newer for macOS; Linux requires extra rendering dependencies and Windows support is experimental (https://github.com/anomalyco/blood/blob/v0.0.28/pkg/ui/README.md). CI attempts compile only, not interactive visual verification.
