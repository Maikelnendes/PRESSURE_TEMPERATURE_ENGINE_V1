import unittest
from v1_6_1.calculation_trace import build_trace
class TraceTests(unittest.TestCase):
 def test_build_and_export(self):
  t=build_trace('P001',inputs={'m':'2 kg','R':'287 J/(kg K)','T':'300 K','V':'0.5 m3'},substitution='(2*287*300)/0.5',steps=['Multiply numerator','Divide by volume'],result_value=344400)
  self.assertEqual(t.result_value,344400)
  self.assertIn('344400',t.to_text())
  self.assertEqual(t.to_dict()['formula_id'],'P001')
 def test_empty_steps_rejected(self):
  with self.assertRaises(ValueError): build_trace('P001',inputs={},substitution='x',steps=[],result_value=1)
 def test_invalid_status_rejected(self):
  with self.assertRaises(ValueError): build_trace('P001',inputs={},substitution='x',steps=['x'],result_value=1,status='FAKE')
if __name__ == '__main__': unittest.main()
