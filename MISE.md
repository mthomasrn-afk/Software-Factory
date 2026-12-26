# Preferred native pinned acquisition — mise 2026.12.13

**A04 operating rule:** Factory-controlled mise 2026.12.13 is the preferred acquisition mechanism for supported pinned external applications. Prefer Factory-hosted distributions where redistribution is cleared; otherwise use approved pinned upstream acquisition. Operational admission is restricted to pinned application acquisition, platform selection, asset identity and checksum verification, archive extraction and verified offline reuse. Task orchestration, build management, general environment management and automatic dependency upgrades are outside the accepted scope. Adopt incrementally in subsequent applicable operations; do not mandate wholesale migration or replace frozen or unsupported acquisition configurations. x64dbg remains UPSTREAM_ONLY.

Factory-controlled distributions, not upstream publisher binaries. [Release, source and compliance](https://github.com/mthomasrn-afk/Software-Factory/releases/tag/uae-01-a02). Exact runtime, source and compliance obligations remain as accepted in UAE-01 A02. Native Windows x64 and Linux x86-64 acquisition only. An acquisition profile is not authorization to execute or redistribute its target. No automatic migration of existing tooling. No Docker, Bash, WSL or additional package manager required on Windows.

## Bootstrap once (no dependency on mise itself)

Review the pinned [bootstrap identities](acquisition/bootstrap-pins.json) from a trusted exact Factory revision. Use Python 3.11+ standard library from an existing compatible host, with a fresh owned scratch root. The following is a deterministic staging command, adapted from the A01 exact-member extraction witness; no new acquisition engine. It will retain the complete original notice-bearing ZIP. The cache must be an owned regular directory, not shared or symlinked. Set the final argument to `offline` for reuse (otherwise `online`). Run the **same** command on Windows PowerShell or Linux shell. Do not run as administrator or trust unreviewed profiles. Preserve the complete release archive and source/compliance links when redistributing.

<!-- BEGIN BOOTSTRAP -->
```python
import hashlib,json,os,pathlib,platform,shutil,stat,sys,tempfile,urllib.request,zipfile
P=pathlib.Path
def check(ok,message):
    if not ok: raise RuntimeError(message)
def verify(p,row):
    check(p.is_file() and not p.is_symlink(),"expected regular file")
    with p.open("rb") as f: digest=hashlib.file_digest(f,"sha256").hexdigest()
    check(p.stat().st_size==row["bytes"] and digest==row["sha256"],"identity mismatch")
check(platform.machine().lower() in ("amd64","x86_64"),"unsupported architecture")
system=platform.system()
check(system in ("Windows","Linux"),"unsupported OS")
root=P(sys.argv[1]).absolute()
pins=json.loads(P(sys.argv[2]).read_text(encoding="utf-8"))
mode=sys.argv[3]
check(mode in ("online","offline"),"unsupported mode")
row=pins["platforms"][system.lower()+"-x64"]
root.mkdir(parents=True,exist_ok=True)
check(root.is_dir() and not root.is_symlink(),"unsafe cache directory")
archive=root/row["filename"]
if not archive.exists():
    check(mode=="online","offline archive missing")
    tmp=root/(row["filename"]+".part")
    with urllib.request.urlopen(pins["release"].replace("/tag/","/download/")+"/"+row["filename"],timeout=120) as response,tmp.open("xb") as out:
        shutil.copyfileobj(response,out)
    verify(tmp,row)
    tmp.rename(archive)
verify(archive,row)
binroot=root/"bin"
if not binroot.exists():
    with tempfile.TemporaryDirectory(prefix="mise-stage-",dir=root) as staging:
        stage=P(staging)/"bin"; stage.mkdir()
        with zipfile.ZipFile(archive) as z:
            for member,identity in row["members"].items():
                matches=[i for i in z.infolist() if i.filename==member]
                check(len(matches)==1 and stat.S_ISREG(matches[0].external_attr>>16),"unsafe/missing executable member")
                dest=stage/P(member).name
                with z.open(matches[0]) as src,dest.open("xb") as out: shutil.copyfileobj(src,out)
                verify(dest,identity)
                if system=="Linux": dest.chmod(0o755)
        stage.rename(binroot)
check(binroot.is_dir() and not binroot.is_symlink(),"unsafe bin directory")
check({p.name for p in binroot.iterdir()}=={P(m).name for m in row["members"]},"unexpected binaries")
for member,identity in row["members"].items(): verify(binroot/P(member).name,identity)
print("MISE_BOOTSTRAP_VERIFIED",system,row["sha256"])
```
<!-- END BOOTSTRAP -->

Run the fenced Python body using standard Python (`python -c '<body above>' <owned-cache-root> <path-to-bootstrap-pins.json> online`), or save that unchanged body temporarily and invoke `python -B <temporary-file> <owned-cache-root> <path-to-bootstrap-pins.json> online`. For offline reuse leave the ZIP and remove/recreate only your own installation directory when fresh extraction is needed; never use an unverified executable. Wrong archive size/hash, missing offline input, unexpected binary, or wrong binary digest stops staging. This is ordinary trusted-workspace staging, not an adversarial concurrent-filesystem or OS sandbox.

## Native operational entry point (each consumer)

Select the consumer's reviewed, pinned `acquisition/mise.toml` from its repository and copy it as `mise.toml` into a new, owned, otherwise empty scratch project directory. Run the native executable by absolute path. In a fresh dedicated environment (set via ordinary process environment, or PowerShell `$env:NAME='value'`), use absolute owned directories for `MISE_CONFIG_DIR`, `MISE_STATE_DIR`, `MISE_DATA_DIR`, `MISE_CACHE_DIR`. Keep config and cache isolated from unrelated projects. Set:

- `MISE_YES=1`, `MISE_AUTO_INSTALL=0`, `MISE_SELF_UPDATE_AUTO=0`, `MISE_DOWNLOAD_CACHE=1`, `MISE_LOCKFILE=0`.
- `MISE_HTTP_RETRIES=0`, `MISE_HTTP_TIMEOUT=60`, `MISE_HTTP_DOWNLOAD_TIMEOUT=120`, `MISE_COLOR=0`.
- `MISE_OFFLINE=0` for online or `MISE_OFFLINE=1` for offline.
- Trust only the reviewed config. From the scratch project directory: `<absolute-mise> trust`, then `<absolute-mise> install http:TOOL_NAME`, and `<absolute-mise> where http:TOOL_NAME`. Stop on a nonzero exit. Do not invoke `mise run` or execute the acquired target merely because it is present.
- Exact URL, SHA-256, size, format and archive layout are native profile fields. Preserve the pinned cache, select a new empty data directory for offline reinstall, and run the same native install with offline mode; after staging, verify expected files from the exact independently verified source archive. Never accept an arbitrary pre-extracted tree as validated. Offline mode is not OS-level network isolation.
- Factory Inspect is a source archive, not a standalone executable; use its own reviewed invocation only when separately authorized. Task is an acquisition witness, not an admitted Design Factory orchestration dependency. x64dbg stays UPSTREAM_ONLY, Windows x64 only; no mirroring, redistribution, or execution.

No private UAE development evidence, recovery archive, historical register, paid service or model call is needed for this standard sequence. Compatible Python, network access for initial staging, the published release and approved immutable target sources are prerequisites. Keep recipient source and legal materials available for maintenance and redistribution, not as runtime dependencies.
