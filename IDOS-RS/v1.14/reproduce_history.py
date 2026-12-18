"""Regenerate historical studies in separate temporary folders, never in place."""
from pathlib import Path
import os,sys,subprocess,tempfile,shutil,hashlib,concurrent.futures,argparse
root=Path(__file__).resolve().parent/'history'
plan={i:['-m unittest discover','compare.py'] for i in range(92,97)}
plan.update({97:['loop.py','refit.py','check.py'],98:['study.py'],99:['recursive.py','check.py'],100:['branches.py','check.py'],101:['review.py'],102:['transfer.py'],103:['timing.py'],104:['discovery.py'],105:['discovery.py'],106:['feedback.py','check.py'],107:['audit.py experiment.py'],108:['study.py','verify.py'],109:['discovery.py','transfer.py'],110:['study.py','verify.py']})
def run(i):
    src=root/('v%03d'%i)
    with tempfile.TemporaryDirectory() as tmp:
        for f in src.rglob('*'):
            if f.suffix=='.py' or f.name=='input.json':
                o=Path(tmp)/f.relative_to(src);o.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(f,o)
        for cmd in plan[i]:
            a=subprocess.run([sys.executable,'-B',*cmd.split()],cwd=tmp,text=True,env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','PYTHONHASHSEED':'0','PYTHONUTF8':'1'},capture_output=True)
            if a.returncode: raise RuntimeError(str(i)+' '+cmd+' '+a.stderr[-550:])
        results=[]
        for f in sorted(src.iterdir()):
            if f.suffix not in ('.csv','.json') or f.name=='input.json' or 'trace' in f.name:continue
            new=Path(tmp)/f.name
            if not new.exists() or new.read_bytes()!=f.read_bytes():raise AssertionError(f'{i} mismatch in {f.name}')
            results.append(f.name)
        if not results:raise AssertionError(str(i))
        return f'v{i:03} verified '+', '.join(results)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Run with assertions enabled')
    p=argparse.ArgumentParser();p.add_argument('versions',nargs='*',type=int);p.add_argument('--jobs',type=int,default=2);args=p.parse_args()
    errors=[]
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for f in concurrent.futures.as_completed([pool.submit(run,i) for i in (args.versions or plan)]):
            try: print(f.result(),flush=True)
            except Exception as e: print('ERROR',e,flush=True);errors.append(str(e))
    if errors:raise SystemExit(1)
