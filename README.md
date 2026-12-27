# Software Factory

Software Factory provides project templates, build and verification tools, and an offline Copier runtime. Each ZIP preserves the package layout used by the tooling. Start with the README inside the package you need. For offline setup and dependency hashes, see [COPIER.md](COPIER.md).

## License scope

Copyright © 2026 Software Factory contributors. The contributors license the original Factory tooling and documentation in this distribution under the GNU General Public License version 3 only (GPL-3.0-only), without warranty. See [LICENSE](LICENSE). This includes the Factory adapters, planners, test runners, build scripts, privacy tools and hosted integration code. Third-party materials retain their own terms as detailed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

The following original template and scaffold material is separately available under the [MIT license](LICENSE-TEMPLATES). Paths are relative to the indicated archive. This permission also applies to copies of that material in generated output.

| Package | MIT material |
| --- | --- |
| CP04 and CP07 | Templates/ |
| CP08 | Candidate/template/ |
| CP09 | Templates/ and Examples/ |
| CP11 | Templates/ inside CP09_Planning_Inputs.zip and goldens/Examples/ |
| CP12 | template/ |
| Copier_v0.1.1.zip | fixtures/safe_template/ |

Keep the MIT notice with copies or substantial portions of these materials. CP09 and its CP11 fixtures contain a proprietary-license placeholder in project metadata. It describes a field for the generated project. Replace it with the intended project license before distributing that project. Do not edit the pinned inputs. Merely using the tools does not set the license of unrelated output. Review any incorporated code and dependencies separately.

## Redistributing the release

1. Keep the root license files, this scope statement, notices, installation guide and corresponding sources with the distribution. The runtime and its source downloads are listed in THIRD_PARTY_NOTICES.md. Offer them together with equally accessible links at no extra charge for as long as the binaries are offered. If publishing a separate release asset, put the source links beside that asset.
2. Preserve authorship, license, attribution, warranty and applicable NOTICE files. Mark modified covered works prominently with the changes and dates. For a changed binary distribution, supply matching preferred source, build and installation scripts and any required installation information. Update the download links and hashes for that version.
3. Check release files with `sha256sum -c SHA256SUMS` from the release root. After publishing, verify the same files can be retrieved without signing in. Keep private maps, credentials, audit evidence and working environments out of releases.

## Public tooling selection and release status — 2026-12-19

Start with the exact archive named by the qualified route and verify it against [SHA256SUMS](SHA256SUMS). **Available to download does not mean qualified for operation.** Do not select by newest filename, replace a frozen dependency by version alone, or use this catalog as execution authority.

- **Native Windows tooling:** use the corrected W01 Windows bindings below for new work within the demonstrated scope. Keep the older Build Provenance, uv, QTD, GTCIA and PyInstaller archives for recovery or explicit frozen bindings only. Build Provenance 0.1.0 can report an incorrect producer version; use 0.1.1 for the supported EP43 producer-reporting route. For standalone link readiness, choose FSLR v2.0.0, not the protected v1.0.0 predecessor.
- **Trusted hosted Copier:** use [Functional Copier rc.3](SF-AUTH-02_Functional_Copier_Integrated_0.1.0-rc.3.zip) for its frozen CP-04/07/08/09 and CP-11 cases. The separately distributed CP-11 v0.1.0 source candidate is planner/reference material, not a generally runnable public CP-11 service. It is not upgraded in place. Legacy Copier/template workflows retain their exact inputs and applicable admission requirements.
- **Hosted CP-12:** use [SFU-04-2.0](SFU-04-2.0_Product_2.0.0-rc.1.zip) for the two supported rendered skeletons only. Do not use it to bypass or qualify the original SFU-04 protected route. For offline Copier authoring, use the pinned runtime as described in [COPIER.md](COPIER.md); keep its [corresponding sources](Copier_Runtime_Sources.zip) and [notices](THIRD_PARTY_NOTICES.md) with redistribution.
- **Offline inventory and Windows testing:** [Offline Inventory CLI 1.0.0](Offline_Inventory_CLI_v1.0.0.zip) ships two source-identical runtime variants apart from declarative profile constants. The exact runtime was qualified within bounded Linux and Windows Server 2025 scope. [Windows Inventory Qualification Harness 1.0.0](Windows_Inventory_Qualification_Harness_v1.0.0.zip) verifies the publication archive and runs the focused witnesses for trusted packages with separate fixture data. The public harness preparation was tested offline, including under Python optimization. It is not an isolation mechanism.
- **Not operational releases:** the SF-PRIV-01 public source candidate is suspended for operational use pending complete workload coverage. Use qualified Repository Privacy and Factory Inspect procedures within their separate limits; do not infer clearance of unsupported or oversized content. The CE01 archive and callable workflow are bounded synthetic host fixtures, not application releases.
- **Preferred acquisition:** select the [mise acquisition route](MISE.md) for supported reviewed digest-pinned external applications; prefer cleared Factory-hosted distributions, otherwise approved pinned upstream. Existing frozen qualified routes remain unchanged; adopt incrementally.
- **Optional Docker execution:** select the bounded [Docker substrate](DOCKER.md) only when the operation benefits from a pinned container environment or portable application delivery. Native routes remain default.
- **External prerequisites:** standard hosted runners and the exact public dependencies named by each supported route are required where applicable. Protected legacy operations still need legitimately supplied operation-specific inputs and access; this repository does not supply issuers, credentials, host access or deployment authority. Retained historical authority material is not an active selector.

## Docker execution substrate — optional bounded admission (2026-12-25)

**PASS_BOUNDED — optional capability, not the default execution route.** Docker Engine/CLI 29.10.2, containerd 2.4.3, runc 1.5.3, Buildx 0.39.1, embedded BuildKit 0.35.2 and Python 3.12.16 Bookworm amd64 OCI are available as the nine exact accepted [Factory release assets](https://github.com/mthomasrn-afk/Software-Factory/releases/tag/sf-docker-01-l05). Verify [release-specific SHA256SUMS](https://github.com/mthomasrn-afk/Software-Factory/releases/download/sf-docker-01-l05/SHA256SUMS), exact sizes and corresponding-source associations in [release-assets.json](https://github.com/mthomasrn-afk/Software-Factory/releases/download/sf-docker-01-l05/release-assets.json). See [DOCKER.md](DOCKER.md) for deterministic staging, installation, verified invocation, portable container export/import, failure reporting, cleanup and legal obligations.

Qualification is bounded to compatible Ubuntu Noble amd64 native execution, and Windows Server 2025 WSL2 Ubuntu Noble actual guest import/execution of the exact Linux-built trusted synthetic image. Windows Server 2022 hosted WSL2 initialization was unavailable; Windows 10 and Windows 11 are documented compatibility only, not tested. Docker Desktop not required. Native Windows containers deferred. Offline-after-staging demonstrated in an isolated namespace, not universal offline initial provisioning. No measured inference savings. Native Windows/Linux remain defaults; select Docker only for justified portable product delivery, complex or conflicting dependencies, repeatable environment reconstruction, reusable builds or network-isolated execution. No new general execution authority or hostile-code sandbox is claimed.


## Preferred mise acquisition — UAE-01-A03/A04 (2026-12-26)

**Standard operating rule (A04):** Factory-controlled mise 2026.12.13 is the preferred acquisition mechanism for supported pinned external applications. Prefer Factory-hosted distributions where redistribution is cleared; otherwise use approved pinned upstream acquisition. Operational admission is restricted to pinned application acquisition, platform selection, asset identity and checksum verification, archive extraction and verified offline reuse. Task orchestration, build management, general environment management and automatic dependency upgrades are outside the accepted scope. Adopt incrementally in subsequent applicable operations; do not mandate wholesale migration or replace frozen or unsupported acquisition configurations. x64dbg remains UPSTREAM_ONLY.

**OPERATIONAL_PASS_BOUNDED — acquisition only.** [Factory-controlled mise 2026.12.13](https://github.com/mthomasrn-afk/Software-Factory/releases/tag/uae-01-a02) is the preferred native acquisition capability for supported exact pinned HTTPS assets, SHA-256/size verification and verified fresh offline extraction. See the [canonical bootstrap and native invocation](https://github.com/mthomasrn-afk/Software-Factory/blob/af47fe702d9fe83b8f1fd9fa43288355fd33fd9b/MISE.md) and [distribution pins](https://github.com/mthomasrn-afk/Software-Factory/blob/af47fe702d9fe83b8f1fd9fa43288355fd33fd9b/acquisition/bootstrap-pins.json). The native entry point is `mise trust`, `mise install http:TOOL_NAME`, then `mise where http:TOOL_NAME` using the dedicated [reviewed profile](acquisition/mise.toml) and isolated directories; no new orchestration or mandatory dependency. Source, compliance and checksums remain on the single A02 release. The Factory Inspect 0.1.2 source archive is the Factory-hosted representative, not a native executable. The exact recipe and profiles passed [native Ubuntu 24.04 and Windows Server 2022 public runner integration](https://github.com/mthomasrn-afk/Evaluation-Sandbox/actions/runs/51980868132): verified bootstrap/target archive identity, executable identity, fresh offline extraction, wrong-checksum refusal. The Design Factory Task reference and Evaluation Lab x64dbg upstream-only profile are separately scoped; neither is a new Factory runtime dependency. No private UAE input, target execution, general tool qualification, OS network isolation or measured inference saving is claimed. No replacement of frozen acquisition providers.

## Filesystem Link Readiness v2.0.0 — 2026-12-19

**Operational successor for bounded standalone native Windows readiness; PASS_BOUNDED.** [Download the exact GPL-3.0-only source ZIP](https://github.com/mthomasrn-afk/Software-Factory/blob/main/Filesystem_Link_Readiness_v2.0.0.zip) (20,229 bytes; SHA-256 `50f13e2472f245f035f2ba431219e97cfa28b347895c232a80c2b003cae69ac6`). See the [checksum index](https://github.com/mthomasrn-afk/Software-Factory/blob/main/SHA256SUMS).

For an otherwise authorized operation, select v2.0.0 for the three fixed synthetic fixtures in a trusted, newly owned temporary workspace. Extract the verified ZIP and run `python -B fslr.py --request-id native` with CPython 3.12.10 x64 on the qualified standard hosted Windows Server 2025 profile. Uses the Python standard library, NTFS and Windows system `cmd.exe`; no standalone-successor dependency on the incumbent controller, legacy envelopes, QHF, WP/WWQ, EP or NEBQ. Use the JSON receipt and exit code; junction-only evidence is not full readiness.

Established scope: actual file and directory symlinks, junction, reparse/type/target checks, sentinel integrity, deterministic receipts and owned nonrecursive cleanup. WinError 1314 was observed through a focused native permission control on a limited service token, not a stock CLI denial claim. No guarantee for ordinary interactive non-admin success, other Windows images, arbitrary targets, adversarial concurrent access, forced-interruption recovery or downstream Copier security assertions. Do not automatically replace an exact legacy dependency with this different invocation contract.

[Public v1.0.0 predecessor](https://github.com/mthomasrn-afk/Software-Factory/blob/main/Filesystem_Link_Readiness_v1.0.0.zip) is retained for recovery and explicitly pinned legacy callers only, not default standalone routing. Its protected execution path and qualifications are unchanged.

## Corrected Windows tooling bindings — 2026-12-19

**PASS_BOUNDED.** Use the exact source archives below together with this README, the root [GPL-3.0-only LICENSE](LICENSE), and applicable notices. The archive revisions are side by side; keep exact older pins only for historical or explicitly frozen workflows. Verify the published bytes against [SHA256SUMS](SHA256SUMS).

| Role | Current public archive |
| --- | --- |
| Build Provenance | [Build_Provenance_Profile_v0.1.1.zip](Build_Provenance_Profile_v0.1.1.zip) |
| uv substrate | [UV_Python_Build_Substrate_v0.1.2-r1.zip](UV_Python_Build_Substrate_v0.1.2-r1.zip) |
| Qualified Tool Deployment (QTD) | [Qualified_Tool_Deployment_Stack_Verification_Profile_v0.1.0-r1.zip](Qualified_Tool_Deployment_Stack_Verification_Profile_v0.1.0-r1.zip) |
| GitHub Tooling Bootstrap (GTCIA) | [GitHub_Tooling_Bootstrap_CI_Adapter_v0.1.0-r1.zip](GitHub_Tooling_Bootstrap_CI_Adapter_v0.1.0-r1.zip) |
| Windows PyInstaller packaging | [PyInstaller_Windows_Packaging_Profile_v0.1.2-r1.zip](PyInstaller_Windows_Packaging_Profile_v0.1.2-r1.zip) |

On standard GitHub-hosted Windows Server 2025, Build Provenance **0.1.1** reports the actual Entry Point **0.4.3** producer identity. Stage the exact public Entry Point/FI/PPBG/AQ set; for QTD pin the full Build Provenance archive digest in the deployment declaration, use a disposable writable tooling root, and preserve delegated archive and producer verification. This is not an authorization to activate or overwrite a production host, nor proof of reproducibility.

For the native build lane, the GTCIA r1 archive includes a Windows bootstrap spec example, `examples/CI_BOOTSTRAP_SPEC.w01-p01.json`. Stage the two digest-pinned workspace archives at its declared paths or explicitly reconcile their relative paths; keep both archive and embedded manifest hashes exact. The composite verifies DBE 0.1.0 and uv substrate 0.1.2-r1. Use CPython 3.12.10 x64, local uv 0.12.23, the exact offline wheelhouse and the frozen lock. Feed the genuine `SYNC_FROZEN` result and verified environment into the r1 PyInstaller packaging profile. The witnessed scope is PyInstaller 6.22.3 ONEFILE and its native smoke result, not ONEDIR, code signing, reproducible binaries or OS-enforced network isolation.

**Modification notices (2026-12-19):** Software Factory contributors corrected Build Provenance's producer version/module evidence check and the uv substrate test oracle (uv runtime is unchanged). The QTD, GTCIA and PyInstaller r1 distributions update only the affected parent binding and manifest; GTCIA also adds the bounded bootstrap example. Their runtime version strings and executable bytes are unchanged. Original archive descriptions may refer to candidate-era acceptance; this dated catalog states the current bounded disposition and does not extend untested claims. No upstream uv or PyInstaller binary is redistributed in these five archives.

## Release notes — 2026-12-18

The contributors integrated the Factory adapters with Copier, packaged an offline runtime and supplied dependency sources. The upstream Copier and Ansible filter Python files are unchanged. See the runtime's LICENSES.md for interpreter packaging changes. The SF-PRIV-01 public candidate has updated licensing metadata and a refreshed manifest. Earlier private-review and qualification references inside packages describe their development history. Publication grants no execution credentials or qualification status.

## Public tooling context: SFU-04-2.0 v2.0.0-rc.1 — 2026-12-19

[Download the qualified source ZIP](SFU-04-2.0_Product_2.0.0-rc.1.zip) (34,270 bytes). Verify SHA-256 `4d94b49005fa9c7c99ae33fdcaadb7aac478bad99a94a499074923ef22e8c386` against [SHA256SUMS](SHA256SUMS) before use.

**PASS_BOUNDED.** This independently versioned renderer operates alongside, not in place of, SFU-04. Use only the frozen public synthetic CP-12 v0.2.1 Inventory and Documents profiles on a trusted disposable GitHub-hosted Ubuntu 24.04 x86-64 runner. The product uses QHF identity and argument-planning helpers, DBE DIRECT and pinned Copier 9.18.2. It renders and independently verifies the skeleton; it does not produce a sealed assignment package, support arbitrary/private templates, or invoke incumbent protected services. See the archive's README and `acquire.py` for exact version and digest pins.

Run the documented fixed Docker workflow with read-only root, isolated networking, nonroot execution, 32 MiB writable tmpfs, 24 PIDs and one CPU. The hosted witness established 192 MiB RAM **plus** up to 192 MiB swap, not 192 MiB total. Duplicate and uncertain operations fail closed. Recovery requires explicit action; publication-edge interruption requires manual reconciliation. Do not claim full legacy QHF or CE01 equivalence or a general hostile-code sandbox.

Public qualification: [functional and lifecycle run](https://github.com/mthomasrn-afk/Evaluation-Sandbox/actions/runs/50519015315), [publication-edge recovery witness](https://github.com/mthomasrn-afk/Evaluation-Sandbox/actions/runs/50519498537) (the original memory criterion failed in that run), and [memory-plus-swap follow-up](https://github.com/mthomasrn-afk/Evaluation-Sandbox/actions/runs/50519849437).

This update adds the independent controller, fixed worker and hosted qualification scripts. The Factory's GPL-3.0-only scope above includes this successor's original Factory tooling; the separate MIT template and upstream terms still apply. Preserve [third-party notices](THIRD_PARTY_NOTICES.md) and the existing [runtime](Portable_Copier_Runtime.zip) and [corresponding sources](Copier_Runtime_Sources.zip) together as documented. The successor ZIP itself contains source only.

## Public tooling context: Functional Copier v0.1.0-rc.3 — 2026-12-19

**Operational, PASS_BOUNDED.** [Download the exact qualified source ZIP](SF-AUTH-02_Functional_Copier_Integrated_0.1.0-rc.3.zip) (38,441 bytes, SHA-256 `761b78114c3c4498fde9aafcccf8ef90e8aa79aa9718b72bc04fabf85ee80ae1`). [Checksum index](SHA256SUMS). rc.3 supersedes the containment-dependent Functional Copier successor routes, not the legacy Copier adapter, SFU-04 protected execution or the separately admitted SFU-04-2.0 CP-12 product.

Use only the fixed trusted profiles on standard GitHub-hosted Windows Server 2022 and Ubuntu 24.04 x64 runners. Run `python -B setup_native.py` with Python 3.12.10 in fresh scratch to obtain the exact hash-verified archive inputs and install the 21 pinned Copier 9.18.2 dependencies. With the venv Python, run `python -B controller.py cp07 new-output.zip` (or the selected profile) and `python -B cp11_runner.py new-run-dir deps/cases.json` for CP-11. The archive includes instructions and the source of the witnessed native workflow. Use a new output path under a trusted parent. No Docker, AppContainer, extra authorization system, or product-level network isolation. Do not execute arbitrary templates or put private inputs on public runners.

Supported: CP-04 two target-profile documents, CP-07 reference scaffold and synthetic checkpoint recovery, CP-08 plan-only documentation and sidecar, CP-09 four frozen CLI/library starter variants and their callable entrypoints, and CP-11 execution and receipts for those four exact CP-09 cases. LOCAL_WINDOWS11 and PY311 are generated metadata, not tests on Windows 11 or Python 3.11. Installed console scripts, real release/deployment and general-purpose untrusted-template execution are outside scope.

Q02 independent review matched all 51 expected file hashes per OS and accepted the bounded result using [the native Windows and Linux witness](https://github.com/mthomasrn-afk/Evaluation-Sandbox/actions/runs/50535274388). This package adds the direct native controller, setup and verification code; it distributes no new runtime binaries. The repository's GPL-3.0-only Factory tooling scope, distinct MIT template terms and [upstream notices](THIRD_PARTY_NOTICES.md) continue to apply. Keep the existing [runtime](Portable_Copier_Runtime.zip) and [corresponding sources](Copier_Runtime_Sources.zip) available as documented.

Python 3.12.10 is the exact witnessed interpreter, not a current security baseline; [later 3.12 security releases](https://www.python.org/downloads/release/python-31216/) contain additional fixes. Use rc.3 only with the pinned trusted inputs on disposable hosted runners. Do not substitute untrusted archives, workloads, or user-controlled workflows.

## CE01 hosted Linux enforcement witness

The existing [CE01 source and synthetic fixture archive](SFU-05_CE01_Operational_Fixture.zip) contains the C guard, Python bootstrap, SQLite fixture, deterministic shell, and interface documentation. Verify it against [SHA256SUMS](SHA256SUMS), then check the included member manifest. The [callable GitHub Actions workflow](.github/workflows/ce01-enforcement-witness.yml) runs the same fixed synthetic job without a push trigger, application inputs, repository checkout, or secrets:

    jobs:
      ce01:
        permissions:
          contents: read
        uses: mthomasrn-afk/Software-Factory/.github/workflows/ce01-enforcement-witness.yml@REVIEWED_COMMIT_SHA

Pin a reviewed full commit SHA. Use an authorized standard Ubuntu 24.04 amd64 hosted runner. The qualification covers the fixed trusted launcher, read-only root, no network or IPC, nonroot execution, dropped capabilities, no new privileges, Landlock and socket restrictions, a 32 MiB FAT workspace (less usable space), one PID, 128 MiB memory, one CPU, and SQLite readback across two launches within one job. Missing required launcher controls must fail before dispatch; do not fall back to direct execution. This is not a hostile-code sandbox, arbitrary application runner, local install, or guarantee of persistence beyond a job. Do not transmit private applications or data through the workflow. The caller's repository and plan determine Actions billing; a callable workflow does not grant runner access. The existing bounded qualification applies to the unchanged job body, not to every caller or future runner image.

## DSG-01 A12 optional deterministic generation — bounded operational admission

**ACCEPT_BOUNDED.** Exact code admitted at commit `c2d9d7c14790deabc31b3852d764565ac1aacd7e`, tree `f1813d109fbdcc770e44e6dfdf812d7a90f86d10`. Native operational qualification: [run 52032763875](https://github.com/mthomasrn-afk/Evaluation-Sandbox/actions/runs/52032763875). [Bounded DSG acquisition, selection and DBE DIRECT workflow](dsg/README.md) uses the already published DSG-01 v1.0.0 release and exact frozen inventory; does not replace existing Copier, Jinja, Python AST or unittest workflows. Datamodel, Cog, LibCST and SQLite-only sqlc are operationally accepted only in the demonstrated composition; Schemagen, Lark and OpenAPI remain AVAILABLE_NOT_EXERCISED. Select only the required plan; automated staging is restricted to the fixed representative composition. Native Windows and Linux remain default. No generalized independent-operation executor, new global Task dependency or POE activation.
