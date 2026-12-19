# Using Copier

See THIRD_PARTY_NOTICES.md for licensing and source locations.

## Pinned offline execution

Use Portable_Copier_Runtime.zip from this release for the CP-11 parent lock and SFU-04 runtime input. Keep both source ZIPs for the Factory adapters and Copier_Runtime_Sources.zip available alongside it. Verify the downloads from the release directory on Linux x86-64.

```sh
sha256sum -c <<'SUMS'
855e77d51f7ffa93ca21719c0172242d80f76d4ba42ee09eace51b1e54dd801e  Portable_Copier_Runtime.zip
56a16279dc1514b7c33cf7c81ed4e0db67d1698d7ec8517329e2a09e0991790d  Copier_Runtime_Sources.zip
df0f904ff9e609e0943da529c2b85d4425ac621f547a518811458f0211eb8c0b  Copier_v0.1.1.zip
c3217191c44a68830d00fb68c505d65785a4ef47b56a2f387a094d7a3ae0e9ec  SFU-04_Hosted_CP12_0.1.0-rc.2.zip
SUMS
```

Stop on any mismatch. Follow the runtime README for host requirements and internal manifest verification. For a standalone installation check, extract a verified copy in a fresh disposable directory outside Git and run these commands from the extracted root.

```sh
sh init.sh
.venv/bin/python -IB -m copier --version
```

Expect 9.18.2. For Factory execution retain the original archive and follow the selected adapter's admission and isolation instructions. A development environment cannot substitute for the pinned runtime.

## Supported offline installation

Use the bundle only in a fresh disposable extraction verified against the release
checksums. For this pinned runtime, `init.sh` is the supported installer: it clears
ambient variables and pip user configuration, uses local wheels only, requires
the lock hashes and refuses source builds. Do not use the resulting pip or its
vendored libraries for index, URL, untrusted package, general development or
network operations. Keep untrusted templates, files and remote sources out of
Factory execution. Use the separate development environment below when networked
installation is necessary. This does not claim that an arbitrarily invoked
Python or pip process is confined; use the Factory's required execution controls.

For an upstream dependency rebuild, follow the source supplement README. Its
jiter review tree omits a benchmark dataset and is not a replacement for the
original Cargo registry artifact. The pinned runtime ZIP and wheel lock did not
change.

## Development on Linux x86-64

Extract the CP-12 template package. From its root, use a fresh CPython 3.12 virtual environment outside the repository. With that environment active and package index access enabled, run

```sh
python -m pip install --only-binary=:all: --require-hashes -r requirements-copier-linux.lock
python -m pip check
python -c "from copier import run_copy; import jinja2_ansible_filters"
```

This installs the dependencies for development. Keep all template checks and execution controls in place.

