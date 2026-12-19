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

## Release notes — 2026-12-18

The contributors integrated the Factory adapters with Copier, packaged an offline runtime and supplied dependency sources. The upstream Copier and Ansible filter Python files are unchanged. See the runtime's LICENSES.md for interpreter packaging changes. The SF-PRIV-01 public candidate has updated licensing metadata and a refreshed manifest. Earlier private-review and qualification references inside packages describe their development history. Publication grants no execution credentials or qualification status.

## Public tooling context: SFU-04-2.0 v2.0.0-rc.1 — 2026-12-19

[Download the qualified source ZIP](SFU-04-2.0_Product_2.0.0-rc.1.zip) (34,270 bytes). Verify SHA-256 `4d94b49005fa9c7c99ae33fdcaadb7aac478bad99a94a499074923ef22e8c386` against [SHA256SUMS](SHA256SUMS) before use.

**PASS_BOUNDED.** This independently versioned renderer operates alongside, not in place of, SFU-04. Use only the frozen public synthetic CP-12 v0.2.1 Inventory and Documents profiles on a trusted disposable GitHub-hosted Ubuntu 24.04 x86-64 runner. The product uses QHF identity and argument-planning helpers, DBE DIRECT and pinned Copier 9.18.2. It renders and independently verifies the skeleton; it does not produce a sealed assignment package, support arbitrary/private templates, or invoke incumbent protected services. See the archive's README and `acquire.py` for exact version and digest pins.

Run the documented fixed Docker workflow with read-only root, isolated networking, nonroot execution, 32 MiB writable tmpfs, 24 PIDs and one CPU. The hosted witness established 192 MiB RAM **plus** up to 192 MiB swap, not 192 MiB total. Duplicate and uncertain operations fail closed. Recovery requires explicit action; publication-edge interruption requires manual reconciliation. Do not claim full legacy QHF or CE01 equivalence or a general hostile-code sandbox.

Public qualification: [functional and lifecycle run](https://github.com/mthomasrn-afk/Evaluation-Sandbox/actions/runs/50519015315), [publication-edge recovery witness](https://github.com/mthomasrn-afk/Evaluation-Sandbox/actions/runs/50519498537) (the original memory criterion failed in that run), and [memory-plus-swap follow-up](https://github.com/mthomasrn-afk/Evaluation-Sandbox/actions/runs/50519849437).

This update adds the independent controller, fixed worker and hosted qualification scripts. The Factory's GPL-3.0-only scope above includes this successor's original Factory tooling; the separate MIT template and upstream terms still apply. Preserve [third-party notices](THIRD_PARTY_NOTICES.md) and the existing [runtime](Portable_Copier_Runtime.zip) and [corresponding sources](Copier_Runtime_Sources.zip) together as documented. The successor ZIP itself contains source only.
