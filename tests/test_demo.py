import unittest,json
from demo import evaluate,judge_score,summarize
class Tests(unittest.TestCase):
    def test_correct(self): self.assertTrue(evaluate('{"label":"bug","explanation":"Error 500"}',{'expected':'bug'})['accepted'])
    def test_wrong(self): self.assertFalse(evaluate('{"label":"question","explanation":"x"}',{'expected':'bug'})['accepted'])
    def test_schema(self):
        for raw in ['oops','[]','{"label":"admin","explanation":"x"}','{"label":[],"explanation":"x"}','{"label":"bug","explanation":""}']:
            self.assertFalse(evaluate(raw,{'expected':'bug'})['schema'])
    def test_judge(self): self.assertAlmostEqual(judge_score('{"exactitud":4,"claridad":5,"completitud":3,"feedback":"x"}')['score'],.8)
    def test_bad_judge(self):
        with self.assertRaises(ValueError): judge_score('{"exactitud":true,"claridad":5,"completitud":3,"feedback":"x"}')
if __name__=='__main__': unittest.main()
