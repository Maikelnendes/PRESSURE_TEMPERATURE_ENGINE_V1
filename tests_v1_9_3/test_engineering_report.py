import tempfile, unittest
from pathlib import Path
from v1_9_3 import build_report_data, generate_pdf_report

class TestReport(unittest.TestCase):
    def test_build_payload(self):
        data=build_report_data("Test","Pressure","V1.8.6",{"P_MPa":1},{"rho":5},
                               trace=["rho = P*M/(ZRT)"], assumptions=["Idealized test"])
        self.assertEqual(data["inputs"]["P_MPa"],1)
        self.assertIn("trace",data)
    def test_pdf_export(self):
        try:
            import reportlab
        except ImportError:
            self.skipTest("ReportLab is optional; install requirements_v1_9.txt")
        with tempfile.TemporaryDirectory() as tmp:
            path=generate_pdf_report(build_report_data("Test","Pressure","V1.8.6",{},{}),
                                     Path(tmp)/"test.pdf")
            self.assertTrue(Path(path).exists())
            self.assertGreater(Path(path).stat().st_size,500)

if __name__ == "__main__": unittest.main()
