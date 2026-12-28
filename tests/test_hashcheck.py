import unittest,sys,os,tempfile,pathlib
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from hashcheck import hashes,verify
class T(unittest.TestCase):
 def test_hash(self):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d)/'a.txt';p.write_text('hello');self.assertTrue(verify(p,hashes(p)['sha256'])['match'])
if __name__=='__main__':unittest.main()
