"""Run inside an isolated temporary directory. Compare tables numerically."""
import tempfile,subprocess,shutil,sys,os,csv
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
    for p in root.glob('*.py'):shutil.copy(p,tmp)
    for name in ('run','stress','analyze','recovery'):
        subprocess.run([sys.executable,'-B',name+'.py'],cwd=tmp,check=True,env={**os.environ,'OPENBLAS_NUM_THREADS':'1'})
    for name,k in [('scores',5),('stress',3),('contrasts',3),('recovery',3)]:
        def rows(d):
            with open(Path(d)/(name+'.csv')) as f:return list(csv.reader(f))
        a,b=rows(root),rows(tmp)
        assert a[0]==b[0] and len(a)==len(b)
        for x,y in zip(a[1:],b[1:]):
            assert x[:k]==y[:k]
            np.testing.assert_allclose(np.array(x[k:],float),np.array(y[k:],float),rtol=0,atol=1e-6,equal_nan=True)
        print(name,len(a)-1,'rows OK')
    for p in root.glob('sample_*.npz'):
        a,b=np.load(p),np.load(Path(tmp)/p.name)
        for k in a.files:np.testing.assert_allclose(a[k],b[k],atol=1e-6,rtol=0)
    print('Samples OK')
