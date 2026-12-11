"""Engineering calculation report generator. PDF rendering requires reportlab."""
from datetime import datetime, timezone
from pathlib import Path

def build_report_data(title, category, engine_version, inputs, results, trace=None,
                      assumptions=None, references=None, status="NOT independently certified"):
    return {
        "title": str(title), "category": str(category), "engine_version": str(engine_version),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "inputs": inputs, "results": results, "trace": trace or [],
        "assumptions": assumptions or [], "references": references or [],
        "status": status,
    }

def _flatten(value, prefix=""):
    lines = []
    if isinstance(value, dict):
        for key, val in value.items():
            lines.extend(_flatten(val, f"{prefix}{key}."))
    elif isinstance(value, (list, tuple)):
        for i, val in enumerate(value):
            lines.extend(_flatten(val, f"{prefix}[{i}] "))
    else:
        lines.append(f"{prefix.rstrip('. ')}: {value}")
    return lines

def generate_pdf_report(report_data, output_path):
    try:
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import mm
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
    except ImportError as exc:
        raise RuntimeError("PDF export requires ReportLab. Install with: python -m pip install reportlab") from exc

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="SmallNote", parent=styles["BodyText"], fontSize=8, leading=10))
    doc = SimpleDocTemplate(str(path), pagesize=A4, rightMargin=18*mm, leftMargin=18*mm,
                            topMargin=16*mm, bottomMargin=16*mm)
    story = [Paragraph(report_data["title"], styles["Title"]),
             Paragraph(f"Category: {report_data['category']} | Engine: {report_data['engine_version']}", styles["BodyText"]),
             Paragraph(f"Generated (UTC): {report_data['generated_at']}", styles["SmallNote"]),
             Spacer(1, 8)]
    def section(label, values):
        story.append(Paragraph(label, styles["Heading2"]))
        lines = _flatten(values)
        if not lines: lines = ["No data supplied."]
        data = [[Paragraph(str(line).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;"), styles["BodyText"])] for line in lines]
        table = Table(data, colWidths=[174*mm], repeatRows=0)
        table.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"TOP"),
                                   ("LINEBELOW",(0,0),(-1,-1),0.25,colors.lightgrey),
                                   ("LEFTPADDING",(0,0),(-1,-1),5),("RIGHTPADDING",(0,0),(-1,-1),5),
                                   ("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4)]))
        story.append(table); story.append(Spacer(1, 6))
    section("Input Data", report_data.get("inputs", {}))
    section("Calculation Results", report_data.get("results", {}))
    section("Formula / Calculation Trace", report_data.get("trace", []))
    section("Assumptions", report_data.get("assumptions", []))
    section("References", report_data.get("references", []))
    story.append(Paragraph(f"Engineering status: {report_data.get('status','')}", styles["SmallNote"]))
    story.append(Spacer(1, 6))
    story.append(Paragraph("This report records software outputs and supplied assumptions. It is not, by itself, an independent design verification or certification.", styles["SmallNote"]))
    doc.build(story)
    return str(path)
