"""PyQt5 desktop GUI. Requires PyQt5 and existing V1.0-V1.6.2 project folders."""
from __future__ import annotations

import sys
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QApplication, QComboBox, QDoubleSpinBox, QFormLayout, QFrame, QGridLayout,
    QHBoxLayout, QLabel, QMainWindow, QMessageBox, QPushButton, QScrollArea,
    QSizePolicy, QTabWidget, QTextEdit, QVBoxLayout, QWidget,
)

from v1_6_1.formula_catalog import list_formulas
from v1_7.calculation_registry import CALCULATIONS, get_calculation, execute_calculation
from v1_7_1.fluid_catalog import list_fluids, get_fluid
from v1_7_2.category_catalog import list_categories, get_category


class PressureTemperatureWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Pressure and Temperature Safety Analysis | V1.7.2")
        self.resize(1180, 820)
        self.setMinimumSize(960, 680)
        self.inputs = {}
        self._build_ui()
        self._load_category_methods(0)
        self._on_fluid_changed()

    def _build_ui(self):
        root = QWidget()
        root_layout = QVBoxLayout(root)
        root_layout.setContentsMargins(22, 18, 22, 18)
        root_layout.setSpacing(14)

        header = QFrame()
        header.setObjectName("header")
        header_layout = QVBoxLayout(header)
        title = QLabel("PRESSURE AND TEMPERATURE SAFETY ANALYSIS")
        title.setObjectName("appTitle")
        subtitle = QLabel("ENGINEERING CALCULATION WORKSPACE  |  VERSION 1.7.2")
        subtitle.setObjectName("subTitle")
        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)
        root_layout.addWidget(header)

        self.tabs = QTabWidget()
        self.tabs.addTab(self._build_calculator_tab(), "Calculation Workspace")
        self.tabs.addTab(self._build_formula_tab(), "Formula Library")
        root_layout.addWidget(self.tabs, 1)

        footer = QLabel("Engineering analysis aid only • Verify inputs, assumptions, units and applicable design requirements independently.")
        footer.setObjectName("footer")
        footer.setWordWrap(True)
        root_layout.addWidget(footer)
        self.setCentralWidget(root)
        self.setStyleSheet("""
            QMainWindow, QWidget { background: #f3f6fa; color: #172235; font-family: Segoe UI; font-size: 10pt; }
            #header { background: #132b46; border-radius: 12px; }
            #appTitle { color: white; font-size: 19pt; font-weight: 700; }
            #subTitle { color: #b8c9dc; font-size: 9pt; letter-spacing: 1px; }
            QTabWidget::pane { border: 1px solid #dce4ee; border-radius: 8px; background: white; }
            QTabBar::tab { background: #e5ebf3; padding: 10px 18px; margin-right: 4px; border-top-left-radius: 6px; border-top-right-radius: 6px; }
            QTabBar::tab:selected { background: white; color: #1263a3; font-weight: 700; }
            QFrame#panel { background: white; border: 1px solid #dce4ee; border-radius: 9px; }
            QLabel#sectionTitle { font-size: 12pt; font-weight: 700; color: #183b5b; }
            QLabel#resultValue { font-size: 23pt; font-weight: 700; color: #087a55; }
            QDoubleSpinBox, QComboBox { background: white; border: 1px solid #cbd6e2; border-radius: 5px; padding: 7px; min-height: 22px; }
            QPushButton { background: #1263a3; color: white; border: none; border-radius: 6px; padding: 10px 18px; font-weight: 700; }
            QPushButton:hover { background: #0d4f85; }
            QTextEdit { background: #fbfcfe; border: 1px solid #dce4ee; border-radius: 6px; padding: 8px; font-family: Consolas; font-size: 9pt; }
            #footer { color: #64748b; font-size: 8pt; }
        """)

    def _panel(self, title_text):
        panel = QFrame()
        panel.setObjectName("panel")
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(16, 14, 16, 14)
        label = QLabel(title_text)
        label.setObjectName("sectionTitle")
        layout.addWidget(label)
        return panel, layout

    def _build_calculator_tab(self):
        page = QWidget()
        outer = QVBoxLayout(page)
        top = QHBoxLayout()
        selector_panel, selector_layout = self._panel("CALCULATION METHOD")
        selector_layout.addWidget(QLabel("ANALYSIS CATEGORY"))
        self.category_combo = QComboBox()
        for category in list_categories():
            self.category_combo.addItem(category.label, category.key)
        self.category_combo.currentIndexChanged.connect(self._load_category_methods)
        selector_layout.addWidget(self.category_combo)

        selector_layout.addWidget(QLabel("CALCULATION METHOD"))
        self.calculation_combo = QComboBox()
        self.calculation_combo.currentIndexChanged.connect(self._load_fields)
        selector_layout.addWidget(self.calculation_combo)
        self.description = QLabel()
        self.description.setWordWrap(True)
        self.description.setStyleSheet("color:#64748b")
        selector_layout.addWidget(self.description)
        selector_layout.addWidget(QLabel("FLUID SELECTION"))
        self.fluid_combo = QComboBox()
        for fluid in list_fluids():
            self.fluid_combo.addItem(fluid.label, fluid.key)
        self.fluid_combo.currentIndexChanged.connect(self._on_fluid_changed)
        selector_layout.addWidget(self.fluid_combo)
        self.fluid_note = QLabel()
        self.fluid_note.setWordWrap(True)
        self.fluid_note.setStyleSheet("color:#64748b; background:#f1f5f9; padding:8px;")
        selector_layout.addWidget(self.fluid_note)
        top.addWidget(selector_panel, 2)

        input_panel, input_layout = self._panel("INPUT PARAMETERS")
        self.form_layout = QFormLayout()
        self.form_layout.setLabelAlignment(Qt.AlignLeft)
        self.form_layout.setVerticalSpacing(9)
        input_layout.addLayout(self.form_layout)
        self.run_button = QPushButton("RUN ENGINE CALCULATION")
        self.run_button.clicked.connect(self._run_calculation)
        input_layout.addWidget(self.run_button)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll_content = QWidget()
        scroll_content_layout = QVBoxLayout(scroll_content)
        scroll_content_layout.addWidget(input_panel)
        scroll_content_layout.addStretch(1)
        scroll.setWidget(scroll_content)
        top.addWidget(scroll, 3)
        outer.addLayout(top, 3)

        bottom = QHBoxLayout()
        result_panel, result_layout = self._panel("RESULT SUMMARY")
        self.result_value = QLabel("Awaiting calculation")
        self.result_value.setObjectName("resultValue")
        self.result_value.setWordWrap(True)
        self.result_unit = QLabel("Run a calculation to display the engine result.")
        self.result_unit.setWordWrap(True)
        result_layout.addWidget(self.result_value)
        result_layout.addWidget(self.result_unit)
        bottom.addWidget(result_panel, 1)

        trace_panel, trace_layout = self._panel("ENGINEERING FORMULA & CALCULATION TRACE")
        self.trace_view = QTextEdit()
        self.trace_view.setReadOnly(True)
        self.trace_view.setPlaceholderText("Formula, input variables, substitution, calculation steps, result and assumptions will appear here.")
        trace_layout.addWidget(self.trace_view)
        bottom.addWidget(trace_panel, 2)
        outer.addLayout(bottom, 4)
        return page

    def _build_formula_tab(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        panel, panel_layout = self._panel("ENGINEERING FORMULA CATALOG")
        self.formula_view = QTextEdit()
        self.formula_view.setReadOnly(True)
        lines = []
        for formula in list_formulas():
            lines.extend([
                f"{formula.formula_id}  |  {formula.name}  [{formula.source_version}]",
                f"Equation: {formula.display_equation}",
                f"Category: {formula.category}    Result: {formula.result_name} ({formula.result_unit})",
                f"Assumptions: {formula.assumptions}", "-" * 88, ""
            ])
        self.formula_view.setPlainText("\n".join(lines))
        panel_layout.addWidget(self.formula_view)
        layout.addWidget(panel)
        return page

    def _load_category_methods(self, index):
        category = get_category(self.category_combo.currentData())
        self.calculation_combo.blockSignals(True)
        self.calculation_combo.clear()
        by_key = {item.key: item for item in CALCULATIONS}
        for key in category.calculation_keys:
            item = by_key[key]
            self.calculation_combo.addItem(item.label, item.key)
        self.calculation_combo.blockSignals(False)
        if category.calculation_keys:
            self.calculation_combo.setEnabled(True)
            self.run_button.setEnabled(True)
            self._load_fields(0)
        else:
            self.calculation_combo.setEnabled(False)
            self.run_button.setEnabled(False)
            self._clear_input_fields()
            self.description.setText(category.availability_note)
            self.result_value.setText("Not yet available")
            self.result_unit.setText("This category is reserved for a future validated calculation workflow.")
            self.trace_view.setPlainText(
                f"CATEGORY: {category.label}\n\n{category.description}\n\n"
                f"IMPLEMENTATION STATUS: NOT ENABLED\n{category.availability_note}\n\n"
                "No calculation has been run. Do not interpret this category as a safety approval."
            )

    def _clear_input_fields(self):
        while self.form_layout.rowCount():
            self.form_layout.removeRow(0)
        self.inputs.clear()

    def _load_fields(self, index):
        self._clear_input_fields()
        key = self.calculation_combo.currentData()
        if not key:
            return
        definition = get_calculation(key)
        self.description.setText(definition.description)
        for field in definition.fields:
            spin = QDoubleSpinBox()
            spin.setDecimals(8)
            spin.setRange(-1.0e15, 1.0e15)
            spin.setSingleStep(max(abs(field.default) / 10.0, 0.01))
            spin.setValue(field.default)
            spin.setKeyboardTracking(False)
            self.inputs[field.key] = spin
            self.form_layout.addRow(f"{field.label} ({field.unit})", spin)
        self._on_fluid_changed()

    def _on_fluid_changed(self, *_):
        if not hasattr(self, "fluid_combo"):
            return
        fluid = get_fluid(self.fluid_combo.currentData())
        self.fluid_note.setText(
            f"Model: {fluid.model}\\nReference: {fluid.source}\\nLimitation: {fluid.limitation}"
        )
        gas_constant = fluid.specific_gas_constant_j_kg_k
        if gas_constant is not None and "specific_gas_constant_j_kg_k" in self.inputs:
            self.inputs["specific_gas_constant_j_kg_k"].setValue(gas_constant)
            self.inputs["specific_gas_constant_j_kg_k"].setToolTip(
                "Derived as R_specific = R_universal / molar_mass. "
                "Ideal-gas approximation; verify applicability."
            )

    def _run_calculation(self):
        key = self.calculation_combo.currentData()
        if not key:
            QMessageBox.information(self, "Calculation Not Available", "This category does not have an enabled calculation method yet.")
            return
        values = {name: widget.value() for name, widget in self.inputs.items()}
        fluid = get_fluid(self.fluid_combo.currentData())
        gas_law_keys = {"ideal_gas_pressure", "temperature_from_pressure"}
        if key in gas_law_keys and fluid.model != "ideal_gas":
            QMessageBox.warning(
                self, "Fluid Model Not Available",
                f"{fluid.label} cannot be processed by the current ideal-gas equation.\\n\\n"
                f"Required backend: {fluid.model}.\\n{fluid.limitation}"
            )
            return
        if key in gas_law_keys and fluid.key == "custom":
            QMessageBox.warning(
                self, "Custom Fluid Properties Required",
                "For Custom Fluid, enter a traceable specific gas constant and verify "
                "the selected thermodynamic model before calculation."
            )
            return
        try:
            execution = execute_calculation(key, values)
            trace = execution.trace
            result = execution.engine_result
            if isinstance(result, (int, float)):
                value_text = f"{result:,.8g}"
                unit_text = trace.result_unit
            elif isinstance(result, dict):
                # Show the primary trace value while retaining full engine output in trace.
                value_text = f"{trace.result_value:,.8g}" if isinstance(trace.result_value, (int, float)) else str(trace.result_value)
                unit_text = trace.result_unit
            else:
                value_text = str(trace.result_value)
                unit_text = trace.result_unit
            self.result_value.setText(value_text)
            self.result_unit.setText(f"{trace.result_name}  |  {unit_text}  |  Status: {trace.status}\nSource: {trace.source_version}")
            detail = trace.to_text()
            detail += "\n\nENGINE RETURN VALUE:\n" + self._format_engine_result(result)
            self.trace_view.setPlainText(detail)
        except Exception as exc:
            QMessageBox.critical(self, "Calculation Error", f"The engine could not complete this calculation.\n\n{type(exc).__name__}: {exc}")

    @staticmethod
    def _format_engine_result(result):
        if hasattr(result, "__dataclass_fields__"):
            from dataclasses import asdict
            result = asdict(result)
        if isinstance(result, dict):
            return "\n".join(f"{key}: {value}" for key, value in result.items())
        return str(result)


def main():
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 10))
    window = PressureTemperatureWindow()
    window.show()
    return app.exec_()


if __name__ == "__main__":
    raise SystemExit(main())
