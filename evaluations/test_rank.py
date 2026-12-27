import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from rank_dishes import rank
class TestRank(unittest.TestCase):
    def test_duplicates(self):
        r=dict(dish='Pulpo',review_id='1',sentiment='positive')
        self.assertEqual(rank([r,r])[0]['observations'],1)
    def test_conflict(self):
        r=dict(dish='Pulpo',review_id='1',sentiment='positive')
        self.assertEqual(rank([r,dict(r,sentiment='negative')])[0]['mixed'],1)
    def test_neutral(self):
        self.assertEqual(rank([dict(dish='Pulpo',review_id='1',sentiment='neutral')]),[])
    def test_rank(self):
        rows=[dict(dish='A',review_id=str(i),sentiment='positive') for i in range(10)]
        rows += [dict(dish='B',review_id='1',sentiment='positive')]
        self.assertEqual(rank(rows)[0]['dish'],'a')
    def test_invalid(self):
        with self.assertRaises(ValueError): rank([dict(dish='A',review_id='1',sentiment='unknown')])
if __name__=='__main__': unittest.main()
