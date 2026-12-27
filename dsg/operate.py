"""Minimal DSG profile binding; trusted owned scratch only, no dynamic resolver.
SPDX-License-Identifier: GPL-3.0-only
"""
import argparse, hashlib, json, os, pathlib, platform, shutil, stat, subprocess, sys, tarfile, tempfile, time, urllib.request, zipfile
P=pathlib.Path
HERE=P(__file__).resolve().parent
FACTORY=HERE.parent
REG=json.loads((HERE/'capabilities.json').read_bytes())
INV_BYTES=(HERE/'release-inventory.json').read_bytes()
if hashlib.sha256(INV_BYTES).hexdigest()!=REG['frozen_inventory_sha256']:raise SystemExit('IDENTITY_MISMATCH inventory')
INV=json.loads(INV_BYTES)
PINS={x['filename']:x for x in INV['assets']}
BASE=REG['release'].replace('/tag/','/download/')+'/'
REP=REG['representative_operations']
OS=platform.system()
HOST={'Windows':'windows-x64','Linux':'linux-x64'}.get(OS)
def check(ok,msg):
 if not ok:raise RuntimeError(msg)
def sha(path):
 with P(path).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def ident(path):return {'bytes':P(path).stat().st_size,'sha256':sha(path)}
def put(p,x):P(p).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n',encoding='utf-8')
def emit(k,**x):print('A12 '+json.dumps({'case':k,**x},sort_keys=True),flush=True)
def profile(host=None):
 h=host or HOST
 check(h in REG['operation_profiles'],'UNSUPPORTED_PLATFORM '+str(h))
 return REG['operation_profiles'][h]
def host_guard():
 check(platform.machine().lower() in ('amd64','x86_64') and HOST in REG['operation_profiles'],'UNSUPPORTED_PLATFORM '+platform.platform())
 if OS=='Linux':
  vals=dict(x.split('=',1) for x in P('/etc/os-release').read_text().splitlines() if '=' in x)
  check(vals.get('ID','').strip('"')=='ubuntu' and vals.get('VERSION_ID','').strip('"')=='24.04','UNSUPPORTED_PLATFORM Linux requires Ubuntu 24.04')
def plan(ops,host=None):
 cfg=profile(host);check(len(set(ops))==len(ops) and all(x in cfg['operations'] for x in ops),'UNSUPPORTED_OPERATION')
 records=[cfg['operations'][x] for x in ops]
 ready=sorted({n for r in records for n in r['runtime_build_assets']}); legal=sorted(({n for r in records for n in r['source_notice_assets']}|{REG['compliance_asset']})-set(ready))
 check(all(n in PINS for n in ready+legal),'MISSING_PINNED_ASSET')
 return {'platform':host or HOST,'operations':ops,'groups':sorted({x['acquisition_group'] for x in records}),'runtime_build':[PINS[n] for n in ready],'source_notice_only':[PINS[n] for n in legal],'runtime_build_bytes':sum(PINS[n]['bytes'] for n in ready),'host_prerequisite':cfg['host_prerequisite']}
def verify(path,row):
 check(path.is_file() and not path.is_symlink(),'MISSING_PINNED_ASSET '+row['filename'])
 check(ident(path)=={'bytes':row['bytes'],'sha256':row['sha256']},'IDENTITY_MISMATCH '+row['filename'])
def acquire(cache,row,offline=False):
 name=row['filename'];check(P(name).name==name and '/' not in name and '\\' not in name,'unsafe pin')
 target=cache/name
 if target.exists() or target.is_symlink():
  verify(target,row);emit('verified cache',filename=name,**ident(target));return target
 check(not offline,'MISSING_PINNED_ASSET '+name)
 temp=target.with_suffix('.part')
 check(not temp.exists(),'incomplete prior acquisition')
 try:
  with urllib.request.urlopen(BASE+name,timeout=120) as r,temp.open('xb') as f:
   total=0
   while chunk:=r.read(1024*1024):
    total+=len(chunk);check(total<=row['bytes'],'IDENTITY_MISMATCH oversized '+name);f.write(chunk)
  verify(temp,row);temp.rename(target)
 finally:temp.unlink(missing_ok=True)
 emit('verified download',filename=name,**ident(target));return target
def safezip(src,dest):
 dest.mkdir(parents=True,exist_ok=False)
 with zipfile.ZipFile(src) as z:
  seen=set()
  for m in z.infolist():
   n=m.filename.rstrip('/'); q=pathlib.PurePosixPath(n)
   check(n and not q.is_absolute() and not any(x in ('..','.') for x in q.parts) and ':' not in n and '\\' not in n,'unsafe ZIP path')
   key=n.casefold() if OS=='Windows' else n
   check(key not in seen,'duplicate ZIP member');seen.add(key)
   typ=stat.S_IFMT(m.external_attr>>16)
   check(typ in (0,stat.S_IFREG,stat.S_IFDIR),'unsupported ZIP member type '+n)
   f=dest.joinpath(*q.parts)
   if m.is_dir():f.mkdir(parents=True,exist_ok=True);continue
   f.parent.mkdir(parents=True,exist_ok=True)
   with z.open(m) as inp,f.open('xb') as out:shutil.copyfileobj(inp,out)
   if OS=='Linux' and m.external_attr>>16&0o111:f.chmod(0o755)
def tarstage(src,dest):
 dest.mkdir(parents=True,exist_ok=False)
 with tarfile.open(src) as t:t.extractall(dest,filter='data')
def run(args,cwd,env=None,label='operation',expect=0):
 args=list(map(str,args));start=time.monotonic()
 r=subprocess.run(args,cwd=cwd,env=env,capture_output=True,timeout=480)
 out=r.stdout.decode('utf-8',errors='replace');err=r.stderr.decode('utf-8',errors='replace')
 emit(label,exit=r.returncode,seconds=round(time.monotonic()-start,3),stdout_sha256=hashlib.sha256(r.stdout).hexdigest(),stderr_sha256=hashlib.sha256(r.stderr).hexdigest(),diagnostic=(out+'\n'+err)[-3500:] if r.returncode!=expect else '')
 if r.returncode!=expect:raise RuntimeError(label+' failed: '+(out+'\n'+err)[-3500:])
 return out.strip()
def offline_env(base=None):
 env={k:v for k,v in (base or os.environ).items() if k not in ('PYTHONHOME','PYTHONPATH','VIRTUAL_ENV','PYTHONSTARTUP') and not k.startswith(('MISE_','GO'))}
 env.update(PIP_NO_INDEX='1',PIP_NO_CACHE_DIR='1',PIP_CONFIG_FILE=os.devnull,PIP_DISABLE_PIP_VERSION_CHECK='1',PYTHONNOUSERSITE='1',PYTHONUTF8='1',HTTP_PROXY='http://127.0.0.1:1',HTTPS_PROXY='http://127.0.0.1:1',ALL_PROXY='http://127.0.0.1:1',NO_PROXY='',GOPROXY='off',GOSUMDB='off',GOTOOLCHAIN='local',GOENV='off',GOWORK='off',GOTELEMETRY='off',CGO_ENABLED='0',GOFLAGS='')
 return env
def expected_failure(k,fn,fragment):
 try:fn()
 except Exception as e:
  check(fragment in str(e),k+' wrong refusal '+str(e));emit(k,result='PASS',diagnostic=str(e))
 else:raise RuntimeError(k+' was not refused')
def mise_sqlc(root,row,cache):
 # Reuse canonical MISE.md bootstrap body and native HTTP workflow; no new tool installation engine.
 doc=(FACTORY/'MISE.md').read_text(encoding='utf-8')
 body=doc.split('<!-- BEGIN BOOTSTRAP -->')[1].split('```python\n')[1].split('```')[0]
 boot=root/'mise-bootstrap';pins=FACTORY/'acquisition/bootstrap-pins.json'
 base={k:v for k,v in os.environ.items() if not k.startswith('MISE_')}
 run([sys.executable,'-c',body,boot,pins,'online'],root,base,'incumbent mise bootstrap')
 exe=boot/'bin'/('mise.exe' if OS=='Windows' else 'mise')
 scope=root/'mise-sqlc';scope.mkdir()
 env={**base,'MISE_CONFIG_DIR':str(scope/'config'),'MISE_STATE_DIR':str(scope/'state'),'MISE_CACHE_DIR':str(scope/'cache'),'MISE_YES':'1','MISE_AUTO_INSTALL':'0','MISE_SELF_UPDATE_AUTO':'0','MISE_DOWNLOAD_CACHE':'1','MISE_HTTP_RETRIES':'0','MISE_HTTP_TIMEOUT':'60','MISE_HTTP_DOWNLOAD_TIMEOUT':'120','MISE_LOCKFILE':'0','MISE_COLOR':'0'}
 for key in ('MISE_CONFIG_DIR','MISE_STATE_DIR'):P(env[key]).mkdir()
 # Exact platform-specific config derived from single frozen registry, not separately maintained pins.
 config=f'[tools."http:dsg-sqlc"]\nversion = "1.31.1-dsg-nopg.1"\nstrip_components = 0\n\n[tools."http:dsg-sqlc".platforms.{HOST}]\nurl = "{BASE+row["filename"]}"\nchecksum = "sha256:{row["sha256"]}"\nsize = {row["bytes"]}\nformat = "zip"\nbin_path = "bin"\n'
 tool='http:dsg-sqlc'
 paths=[]
 for label in ('online','offline'):
  work=scope/label;work.mkdir();(work/'mise.toml').write_text(config,encoding='utf-8')
  local={**env,'MISE_DATA_DIR':str(scope/('data-'+label)),'MISE_OFFLINE':'1' if label=='offline' else '0'}
  if label=='offline':local.update({k:'http://127.0.0.1:1' for k in ('HTTP_PROXY','HTTPS_PROXY','ALL_PROXY')});local['NO_PROXY']=''
  run([exe,'trust'],work,local,'mise '+label+' trust')
  run([exe,'install',tool],work,local,'mise '+label+' install')
  installed=P(run([exe,'where',tool],work,local,'mise '+label+' where').splitlines()[-1])
  check(installed.is_dir(),'mise installed target missing')
  matches=[p for p in (scope/'cache').rglob('*') if p.is_file() and p.stat().st_size==row['bytes'] and sha(p)==row['sha256']]
  check(matches,'mise cache exact original missing')
  archive=cache/row['filename']
  if not archive.exists():shutil.copyfile(matches[0],archive)
  verify(archive,row)
  with zipfile.ZipFile(archive) as z:
   member='bin/sqlc'+('.exe' if OS=='Windows' else '')
   with z.open(member) as f: expected=hashlib.file_digest(f,'sha256').hexdigest()
  sqlc=installed/member
  check(sqlc.is_file() and sha(sqlc)==expected,'mise extraction mismatch')
  if OS=='Linux':sqlc.chmod(0o755)
  emit('mise exact asset and executable',mode=label,archive=ident(archive),executable=ident(sqlc),profile_sha256=hashlib.sha256(config.encode()).hexdigest())
  paths.append(sqlc)
 check(ident(paths[0])==ident(paths[1]),'offline mise replay differs')
 return paths[1],config
def choose(dirs,token):
 v=[x for n,x in dirs.items() if token in n];check(len(v)==1,'missing or ambiguous asset '+token);return v[0]
def linux_python(root,dirs):
 base=choose(dirs,'CPython-Linux-x64');runtime=root/'python-runtime';tarstage(base/'python-runtime.tar',runtime)
 pyroot=runtime/'python';py=pyroot/'run-python';local=pyroot/'run-local'
 for x in (py,local):check(x.is_file(),'missing runtime launcher');x.chmod(0o755)
 env=offline_env()
 run([py,'-IB','-c','import sys,sqlite3; assert sys.version_info[:3]==(3,12,3); print(sys.version,sqlite3.sqlite_version)'],root,env,'Linux exact runtime')
 pips=list((pyroot/'bootstrap-wheels').glob('pip-*.whl'));check(len(pips)==1,'missing shipped pip wheel')
 cmds={}
 for key,token in [('datatype','A01-Wheelhouse-linux'),('libcst','B01-Wheelhouse-linux')]:
  bundle=choose(dirs,token);venv=root/('venv-'+key)
  run([py,'-IB','-m','venv','--without-pip',venv],root,env,'create '+key+' venv')
  cmd=[str(local),str(venv/'bin/python')]
  bootstrap='import runpy,sys; w=sys.argv[1];sys.path.insert(0,w);sys.argv=["pip","--isolated","install","--no-index","--no-deps","--no-cache-dir",w];runpy.run_module("pip",run_name="__main__")'
  run(cmd+['-IB','-c',bootstrap,str(pips[0])],root,env,'bootstrap shipped pip')
  wheels=sorted((bundle/'wheelhouse').glob('*.whl'));check(wheels,'missing wheelhouse')
  req=root/(key+'-requirements.txt')
  req.write_text(''.join(w.as_uri()+' --hash=sha256:'+sha(w)+'\n' for w in wheels),encoding='utf-8')
  run(cmd+['-IB','-m','pip','--isolated','install','--no-index','--no-deps','--no-cache-dir','--require-hashes','-r',req],root,env,'install exact '+key+' closure')
  run(cmd+['-IB','-m','pip','--isolated','check'],root,env,key+' dependency check')
  cmds[key]=cmd
 cog=choose(dirs,'Cog-3');cogsite=root/'cogsite'
 run([py,'-IB',cog/'install_offline.py',cog,cogsite],root,env,'accepted Cog offline installer')
 cmds['cog']=[str(py)];cmds['cogsite']=str(cogsite)
 return cmds
def windows_python(root,dirs,cache):
 rt=choose(dirs,'A10-R2_Windows-x64');ext=choose(dirs,'Windows-GNU-Extension-Dependencies');installer=choose(dirs,'GNU-and-Offline-Installer')
 tar=P(os.environ['SystemRoot'])/'System32/tar.exe'
 check(tar.is_file(),'native Zstandard-capable tar prerequisite missing')
 pkgs=sorted((ext/'original-msys2').glob('*.pkg.tar.zst'));check(len(pkgs)==4,'expected four exact GNU packages')
 env=offline_env()
 for pkg in pkgs:run([tar,'-xf',pkg,'-C',rt,'ucrt64/'],root,env,'native GNU extension staging')
 src=list((ext/'libcst-source').glob('*.tar.gz'));check(len(src)==1,'missing pinned LibCST source')
 tree=root/'libcst-source';tarstage(src[0],tree)
 source=list(tree.glob('*/libcst'));check(len(source)==1,'ambiguous LibCST tree')
 shutil.copyfile(installer/'native.cp314-mingw_x86_64_ucrt_gnu.pyd',source[0]/'native.cp314-mingw_x86_64_ucrt_gnu.pyd')
 py=rt/'ucrt64/bin/python.exe';check(py.is_file(),'native interpreter absent')
 env.update(PATH=str(py.parent)+os.pathsep+str(P(os.environ['SystemRoot'])/'System32'),DSG_LIBCST_SOURCE=str(source[0].parent))
 run([py,'-IB','-c','import sys,sysconfig,sqlite3;assert sys.version_info[:3]==(3,14,11);assert sysconfig.get_config_var("EXT_SUFFIX").endswith("ucrt_gnu.pyd");print(sys.version,sqlite3.sqlite_version)'],root,env,'Windows exact GNU runtime')
 scope=root/'consumer';scope.mkdir()
 run([py,'-IB',installer/'seed-inherited.py',cache],scope,env,'accepted inherited seed')
 out=run([py,'-IB',installer/'portable-consumer.py','--install-only'],scope,env,'accepted five-profile native installer')
 line=next(x for x in out.splitlines() if x.startswith('INSTALLED_OFFLINE_FIVE '))
 vals=json.loads(line.split(' ',1)[1])
 return {'datatype':[vals['A01']],'libcst':[vals['B01']],'cog':[vals['B03']],'cogsite':'','runtime_path':str(py.parent)}
def stage(root,cache):
 host_guard();root.mkdir(parents=True,exist_ok=False);cache.mkdir(parents=True,exist_ok=True)
 check(not root.is_symlink() and not cache.is_symlink(),'unsafe root')
 cfg=profile();p=plan(REP);put(root/'acquisition-plan.json',p);emit('selected plan',platform=HOST,count=len(p['runtime_build']),bytes=p['runtime_build_bytes'],groups=p['groups'])
 dirs={};sqlc,config=mise_sqlc(root,PINS[cfg['sqlc_asset']],cache);(root/'mise-sqlc.toml').write_text(config,encoding='utf-8')
 for row in p['runtime_build']:
  n=row['filename']
  arc=acquire(cache,row,offline=(n==cfg['sqlc_asset']))
  if n==cfg['sqlc_asset']:continue
  # No extraction of seed ZIPs needed on Windows: accepted seed verifies and reads originals directly.
  if OS=='Windows' and any(x in n for x in ('Wheelhouse-','Cog-3','Lark-1')):continue
  dest=root/('asset-'+str(len(dirs)));safezip(arc,dest);dirs[n]=dest
 cogpin=next(r for r in p['runtime_build'] if 'Cog-3' in r['filename'])
 fault=root/'controlled-fault';fault.mkdir()
 expected_failure('missing offline input refused',lambda:acquire(fault,cogpin,True),'MISSING_PINNED_ASSET')
 (fault/cogpin['filename']).write_bytes(b'corrupt')
 expected_failure('wrong cached digest refused',lambda:acquire(fault,cogpin,True),'IDENTITY_MISMATCH')
 shutil.copyfile(cache/cogpin['filename'],fault/cogpin['filename'])
 acquire(fault,cogpin,True);emit('recovery exact cache',result='PASS')
 shutil.rmtree(fault)
 go_root=dirs[cfg['go_asset']]
 choices=[x for x in go_root.rglob('go.exe' if OS=='Windows' else 'go') if x.is_file() and x.parent.name=='bin']
 if not choices:
  nested=[x for x in go_root.rglob('*') if x.is_file() and (x.name.endswith('.tar.gz') or x.name.endswith('.zip'))]
  check(len(nested)==1,'ambiguous Go archive layout')
  out=root/'go-toolchain'
  if nested[0].suffix=='.zip':safezip(nested[0],out)
  else:tarstage(nested[0],out)
  choices=[x for x in out.rglob('go.exe' if OS=='Windows' else 'go') if x.is_file() and x.parent.name=='bin']
 check(len(choices)==1,'Go executable missing/ambiguous')
 go=choices[0]
 if OS=='Linux':go.chmod(0o755)
 check('go1.26.12' in run([go,'version'],root,offline_env(),'exact Go version'),'Go version mismatch')
 cmds=windows_python(root,dirs,cache) if OS=='Windows' else linux_python(root,dirs)
 result={'host':HOST,'python_commands':cmds,'sqlc':str(sqlc),'sqlc_identity':ident(sqlc),'go':str(go),'go_identity':ident(go),'asset_count':len(p['runtime_build']),'bytes':p['runtime_build_bytes'],'cache':str(cache)}
 put(root/'stage.json',result);return result
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('command',choices=['list','plan','stage']);a.add_argument('--host');a.add_argument('--operations',nargs='+',default=REP);a.add_argument('--root',type=P);a.add_argument('--cache',type=P)
 q=a.parse_args()
 if q.command=='list':print(json.dumps(REG,indent=2))
 elif q.command=='plan':print(json.dumps(plan(q.operations,q.host),indent=2))
 else:
  check(q.root and q.cache,'stage requires owned --root and --cache');check(q.operations==REP and q.host in (None,HOST),'only fixed representative stage is exercised; others are plan-only')
  stage(q.root.resolve(),q.cache.resolve())
