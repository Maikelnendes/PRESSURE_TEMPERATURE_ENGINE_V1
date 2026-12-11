"""End-to-end demonstration using isolated local SQLite files."""
from pathlib import Path
from v1_9_1 import FluidDatabase, FluidRecord
from v1_9_2 import CalculationHistory
from v1_9_3 import build_report_data, generate_pdf_report
from v1_9_4 import QACheck, run_qa_suite, write_qa_json

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"demo_output"
db=FluidDatabase(DATA/"fluids.sqlite")
if db.get("DEMO_CH4") is None:
    db.add(FluidRecord("DEMO_CH4","Methane demo","pure_gas",0.016043,190.56,4.5992,0.011,
                       "Illustrative example data; verify before engineering use"))
request=db.to_property_request("DEMO_CH4",1.0,300.0)
history=CalculationHistory(DATA/"history.sqlite")
item=history.add("fluid_properties","V1.8.6","Methane property demo",request,
                 {"note":"Connect to V1.8.6 fluid_service in application integration."},
                 trace=["Property request prepared; calculation not executed in this demo."])
report=build_report_data("Fluid Property Demo","Fluid Properties","V1.9",
                         request,item["results"],trace=item["trace"],
                         assumptions=["Illustrative record only; no EOS result calculated."],
                         references=[db.get("DEMO_CH4").data_source])
generate_pdf_report(report,DATA/"engineering_report_demo.pdf")
qa=run_qa_suite([QACheck("fluid_record_exists",lambda: db.get("DEMO_CH4") is not None,"database"),
                 QACheck("history_record_exists",lambda: history.get(item["calculation_id"]) is not None,"history")])
write_qa_json(qa,DATA/"qa_report.json")
print("V1.9 demo completed:", DATA)
print("QA:", qa["summary"])
