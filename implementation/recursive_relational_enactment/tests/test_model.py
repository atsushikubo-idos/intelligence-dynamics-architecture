import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from model import run
class Tests(unittest.TestCase):
 def test_repeat(self): self.assertEqual(run(2,'recursive',5,'shift'),run(2,'recursive',5,'shift'))
 def test_fixed(self): self.assertTrue(all(v[3]==15 for v in run(1,'fixed',5,'shift')[0]))
 def test_guard(self): self.assertTrue(all(v[3]>0 for s in range(20) for v in run(s,'guarded',5,'shift')[0]))
 def test_absorbing(self):
  for s in range(20):
   masks=[v[3] for v in run(s,'recursive',5,'shift')[0]]
   if 0 in masks:self.assertEqual(set(masks[masks.index(0):]),{0})
 def test_probe(self):
  b,_=run(1,'adaptive',5,'shift'); z,_=run(1,'adaptive',5,'shift',(20,'H',.1));self.assertEqual(b[:20],z[:20]);self.assertNotEqual(b[20],z[20])
 def test_zero(self):self.assertEqual(run(1,'adaptive',5,'shift'),run(1,'adaptive',5,'shift',(20,'A',0)))
if __name__=='__main__':unittest.main()
