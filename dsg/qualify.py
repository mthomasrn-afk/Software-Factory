"""Native public-runner witness through qualified DBE DIRECT.
SPDX-License-Identifier: GPL-3.0-only
"""
import hashlib,json,os,pathlib,platform,shutil,sys,time
from operate import HERE,FACTORY,HOST,REG,REP,plan,stage,safezip,run,check,emit,ident,put,expected_failure,offline_env
P=pathlib.Path
def main():
 root=P(sys.argv[1]).resolve();report=P(sys.argv[2]).resolve()
 check(os.getenv('GITHUB_ACTIONS')=='true' and os.getenv('GITHUB_REPOSITORY')=='mthomasrn-afk/Evaluation-Sandbox' and os.getenv('RUNNER_ARCH')=='X64','unsupported runner')
 root.mkdir(parents=True,exist_ok=False);report.mkdir(parents=True,exist_ok=True)
 put(report/'host.json',{'host':HOST,'runner_os':os.getenv('RUNNER_OS'),'runner_arch':os.getenv('RUNNER_ARCH'),'image':os.getenv('ImageOS'),'image_version':os.getenv('ImageVersion'),'run_id':os.getenv('GITHUB_RUN_ID'),'workflow_commit':os.getenv('GITHUB_SHA'),'bootstrap_python':platform.python_version(),'factory_commit':os.getenv('DSG_FACTORY_COMMIT')})
 emit('host',**json.loads((report/'host.json').read_bytes()))
 expected_failure('unsupported platform refused',lambda:plan(REP,'macos-arm64'),'UNSUPPORTED_PLATFORM')
 stage_start=time.monotonic();data=stage(root/'stage',root/'cache');stage_sec=round(time.monotonic()-stage_start,3)
 put(report/'stage.json',data);shutil.copyfile(root/'stage/acquisition-plan.json',report/'acquisition-plan.json')
 shutil.copyfile(root/'stage/mise-sqlc.toml',report/'mise-sqlc.toml')
 emit('staging complete',seconds=stage_sec,selected_bytes=data['bytes'],selected_assets=data['asset_count'])
 archive=FACTORY/'Deterministic_Build_Execution_Profile_v0.1.0.zip'
 check(ident(archive)=={'bytes':19372,'sha256':'f7ffd4f8d4c2444b50d287c33888b47cc433bfc794af51c9a2c168733d28e222'},'DBE identity mismatch')
 dbe=root/'dbe';safezip(archive,dbe)
 engine=list(dbe.glob('*/proj0072_build_execution.py'));check(len(engine)==1,'DBE entry missing');engine=engine[0]
 env=offline_env();host_keys=['PATH','SYSTEMROOT','SystemRoot','WINDIR','COMSPEC','PATHEXT','TEMP','TMP','TMPDIR','HOME','USERPROFILE','SYSTEMDRIVE','LANG','LC_ALL','LD_LIBRARY_PATH']
 inherit=[k for k in host_keys if k in os.environ]
 # Windows environment variable names case insensitive, avoid aliases/duplicate.
 if 'SYSTEMROOT' in inherit and 'SystemRoot' in inherit:inherit.remove('SystemRoot')
 def invoke(name,command,expected=False,invalid=False):
  w=root/name;w.mkdir();shutil.copytree(HERE/'fixtures',w/'inputs')
  if invalid:
   shutil.copyfile(w/'inputs/schema.sql',w/'schema.sql');shutil.copyfile(w/'inputs/sqlc.yaml',w/'sqlc.yaml')
   (w/'query.sql').write_text('-- name: Bad :many\nSELECT missing_column FROM items;\n',encoding='utf-8')
  target=w/'out' if not invalid else w/'store'
  decl={'schema':'proj0072.build-execution-declaration.v1','request_id':'DSG-A12-'+name,'build_root':str(w),'observed_roots':[str(w)],'allowed_mutation_roots':[str(target)],'network':{'policy':'DENY'},'environment':{'allowlist':inherit,'inherit':inherit,'set':{}},'bounds':{'timeout_seconds':480,'max_output_bytes':4194304,'max_snapshot_files':5000,'max_snapshot_bytes':104857600},'result_policy':{'success_exit_codes':[0] if not expected else [],'expected_failure_exit_codes':[1] if expected else []},'backend':{'kind':'DIRECT','steps':[{'argv':list(map(str,command)),'cwd':'.','boundary':'direct'}]}}
  folder=report/name;folder.mkdir();declaration=folder/'declaration.json';put(declaration,decl)
  start=time.monotonic()
  try:run([sys.executable,'-B',engine,'--declaration',declaration,'--output-dir',folder/'DBE'],w,env,'DBE '+name)
  finally:
   for n in ('STDOUT.bin','STDERR.bin'):
    p=folder/'DBE'/n
    if p.is_file():print(n,name,p.read_text(encoding='utf-8',errors='replace')[-8000:],flush=True)
  result=json.loads((folder/'DBE/BUILD_RESULT.json').read_bytes())
  check(result['disposition']==('BUILD_FAILED_EXPECTED' if expected else 'BUILD_SUCCEEDED') and result['mutation_violation_count']==0,'DBE result not expected')
  if invalid:
   check(not target.exists() or not any(target.iterdir()),'failed generation left outputs');return {'route':name,'result':'EXPECTED_FAILURE','seconds':round(time.monotonic()-start,3)}
  receipt=json.loads((w/'out/result.json').read_bytes());receipt['seconds']=round(time.monotonic()-start,3);put(folder/'functional-result.json',receipt)
  # Keep generated source and literal evidence; no build caches or repeated environments in evidence.
  for n in receipt['generated']:
   dst=folder/'generated'/n;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(w/'out'/n,dst)
  return receipt
 command=lambda mode:[sys.executable,'-B',HERE/'build_demo.py',root/'stage',mode]
 # Cold integrated, expected execution refusal, recovered clean repeat, matched manually authored control.
 r1=invoke('integrated-first',command('integrated'))
 rbad=invoke('invalid-sql',[data['sqlc'],'generate','-f','sqlc.yaml'],True,True)
 r2=invoke('integrated-repeat',command('integrated'))
 baseline=invoke('manual-control',command('manual'))
 check(r1['generated']==r2['generated'],'REPRODUCIBILITY_FAILURE')
 put(report/'SUMMARY.json',{'status':'PASS','host':HOST,'stage_seconds':stage_sec,'first':r1,'repeat':r2,'failure':rbad,'baseline':baseline,'repeat_raw_identity':True,'proxy_boundary':'Four hand-authored control outputs, four integrated deterministic generation/transform steps; both designed by model before execution. No run-time model calls or manual output edits, not token accounting or a measured human-vs-model baseline.','network_boundary':'Pinned acquisition only; after staging offline pip/Go flags, Python socket audit on generator/validation and DBE declaration-level controls. No OS network isolation claim.','observed_root_boundary':'DBE observes and protects fresh build root; separate disposable native Go cache, acquisition/installation outside observed root.'})
 emit('native operational complete',summary=json.loads((report/'SUMMARY.json').read_bytes()))
if __name__=='__main__':main()
