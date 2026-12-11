import tempfile, unittest
from pathlib import Path
from v1_9_4 import QACheck, run_qa_suite, write_qa_json

class TestQA(unittest.TestCase):
    def test_pass_and_fail_capture(self):
        report=run_qa_suite([
            QACheck("good",lambda: True,"unit"),
            QACheck("bad",lambda: (_ for _ in ()).throw(ValueError("bad input")),"validation")])
        self.assertEqual(report["summary"]["passed"],1)
        self.assertEqual(report["summary"]["failed"],1)
        self.assertEqual(report["summary"]["status"],"FAIL")
    def test_write_report(self):
        report=run_qa_suite([QACheck("ok",lambda: True)])
        with tempfile.TemporaryDirectory() as tmp:
            path=write_qa_json(report,Path(tmp)/"qa.json")
            self.assertTrue(Path(path).exists())

if __name__ == "__main__": unittest.main()
