import unittest
from study import shortlist, evaluate, CAT, NUM
import pandas as pd

class Ranking(unittest.TestCase):
    def test_tie(self):
        self.assertEqual(list(shortlist([.8,.8,.2],1)), [0])

    def test_capacity(self):
        with self.assertRaises(ValueError):
            shortlist([1], 2)

    def test_no_call_duration(self):
        self.assertNotIn('duration', CAT+NUM)
        frame = pd.DataFrame({k: ['a','b']*150 for k in CAT})
        for k in NUM:
            frame[k] = 1
        frame['y'] = ['yes','no']*150
        self.assertEqual(evaluate(frame)['budget'],12)
