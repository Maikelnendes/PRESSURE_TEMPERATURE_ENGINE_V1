import json

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QComboBox, QFormLayout,
    QDoubleSpinBox, QTextEdit, QMessageBox,
    QStackedWidget, QFrame, QScrollArea
)
from PyQt5.QtCore import Qt

from app_v2.core.engine_registry import (
    get_legacy_calculations,
    get_fluid_engines,
)
from app_v2.services.application_service import ApplicationService
from app_v2.gui.dashboard import Dashboard


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "PRESSURE TEMPERATURE ENGINE | V2.0"
        )
        self.resize(1250, 800)

        self.application_service = ApplicationService()
        self.calculations = get_legacy_calculations()
        self.fluid_engines = get_fluid_engines()

        self.current_fields = {}
        self.last_calculation = None

        self._build_interface()
        self._load_categories()

    # --------------------------------------------------
    # MAIN INTERFACE
    # --------------------------------------------------

    def _build_interface(self):
        central = QWidget()
        self.setCentralWidget(central)

        root = QHBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(235)

        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(18, 25, 18, 20)

        brand = QLabel("PRESSURE\nTEMPERATURE\nENGINE")
        brand.setObjectName("brand")
        sidebar_layout.addWidget(brand)

        version = QLabel("ENGINEERING SUITE  |  V2.0")
        version.setObjectName("sidebarVersion")
        sidebar_layout.addWidget(version)

        sidebar_layout.addSpacing(35)

        self.dashboard_button = QPushButton("Dashboard")
        self.workspace_button = QPushButton("Calculation Workspace")

        for button in (
            self.dashboard_button,
            self.workspace_button,
        ):
            button.setObjectName("navButton")
            button.setMinimumHeight(43)
            sidebar_layout.addWidget(button)

        sidebar_layout.addStretch()

        footer = QLabel("Engineering Application\nV2.0")
        footer.setObjectName("sidebarFooter")
        sidebar_layout.addWidget(footer)

        self.pages = QStackedWidget()

        self.dashboard = Dashboard(
            calculation_count=len(self.calculations),
            fluid_count=len(self.fluid_engines),
        )

        self.workspace = self._build_workspace()

        self.pages.addWidget(self.dashboard)
        self.pages.addWidget(self.workspace)

        self.dashboard_button.clicked.connect(
            lambda: self.pages.setCurrentIndex(0)
        )
        self.workspace_button.clicked.connect(
            lambda: self.pages.setCurrentIndex(1)
        )

        root.addWidget(sidebar)
        root.addWidget(self.pages, 1)

        self.statusBar().showMessage(
            "V2.0 | Application initialized"
        )

        self._apply_style()

    # --------------------------------------------------
    # CALCULATION WORKSPACE
    # --------------------------------------------------

    def _build_workspace(self):
        page = QWidget()
        outer = QVBoxLayout(page)
        outer.setContentsMargins(25, 22, 25, 20)
        outer.setSpacing(12)

        title = QLabel("CALCULATION WORKSPACE")
        title.setObjectName("pageTitle")
        outer.addWidget(title)

        description = QLabel(
            "Select an engineering category and calculation engine."
        )
        description.setObjectName("subtitle")
        outer.addWidget(description)

        selection_frame = QFrame()
        selection_frame.setObjectName("panel")

        selection_layout = QFormLayout(selection_frame)

        self.category_combo = QComboBox()
        self.calculation_combo = QComboBox()

        selection_layout.addRow(
            "Engineering Category:",
            self.category_combo,
        )
        selection_layout.addRow(
            "Calculation:",
            self.calculation_combo,
        )

        outer.addWidget(selection_frame)

        input_title = QLabel("INPUT PARAMETERS")
        input_title.setObjectName("sectionTitle")
        outer.addWidget(input_title)

        input_frame = QFrame()
        input_frame.setObjectName("panel")

        self.input_form = QFormLayout(input_frame)
        self.input_form.setVerticalSpacing(10)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(input_frame)
        scroll.setMinimumHeight(190)
        scroll.setMaximumHeight(300)

        outer.addWidget(scroll)

        button_row = QHBoxLayout()

        self.calculate_button = QPushButton("RUN CALCULATION")
        self.report_button = QPushButton("GENERATE PDF REPORT")
        self.report_button.setEnabled(False)

        self.calculate_button.clicked.connect(
            self._run_calculation
        )
        self.report_button.clicked.connect(
            self._generate_report
        )

        button_row.addWidget(self.calculate_button)
        button_row.addWidget(self.report_button)

        outer.addLayout(button_row)

        result_title = QLabel("CALCULATION RESULT")
        result_title.setObjectName("sectionTitle")
        outer.addWidget(result_title)

        self.result_output = QTextEdit()
        self.result_output.setReadOnly(True)
        self.result_output.setMinimumHeight(190)

        outer.addWidget(self.result_output, 1)

        self.category_combo.currentTextChanged.connect(
            self._category_changed
        )
        self.calculation_combo.currentIndexChanged.connect(
            self._calculation_changed
        )

        return page

    # --------------------------------------------------
    # CATEGORY AND ENGINE SELECTION
    # --------------------------------------------------

    def _load_categories(self):
        categories = sorted({
            item.get("category", "Uncategorized")
            for item in self.calculations
        })

        self.category_combo.clear()
        self.category_combo.addItems(categories)

    def _category_changed(self, category):
        self.calculation_combo.blockSignals(True)
        self.calculation_combo.clear()

        for item in self.calculations:
            if item.get("category") == category:
                self.calculation_combo.addItem(
                    item.get("label", item["key"]),
                    item["key"],
                )

        self.calculation_combo.blockSignals(False)
        self._calculation_changed()

    def _calculation_changed(self, *_):
        self._clear_input_fields()

        index = self.calculation_combo.currentIndex()
        if index < 0:
            return

        key = self.calculation_combo.itemData(index)

        definition = next(
            (
                item for item in self.calculations
                if item["key"] == key
            ),
            None,
        )

        if definition is None:
            return

        for field in definition.get("fields", []):
            key = field["key"]
            label = field.get("label", key)
            unit = field.get("unit", "")
            default = field.get("default", 0.0)

            spin = QDoubleSpinBox()
            spin.setRange(-1e15, 1e15)
            spin.setDecimals(8)
            spin.setSingleStep(1.0)
            spin.setValue(float(default or 0.0))
            spin.setMinimumWidth(220)

            self.current_fields[key] = spin

            field_label = (
                f"{label} ({unit})" if unit else label
            )

            self.input_form.addRow(field_label, spin)

    def _clear_input_fields(self):
        self.current_fields.clear()

        while self.input_form.rowCount():
            self.input_form.removeRow(0)

    # --------------------------------------------------
    # CALCULATION EXECUTION
    # --------------------------------------------------

    def _run_calculation(self):
        index = self.calculation_combo.currentIndex()

        if index < 0:
            QMessageBox.warning(
                self,
                "Calculation",
                "Please select a calculation.",
            )
            return

        calculation_key = self.calculation_combo.itemData(index)

        values = {
            key: widget.value()
            for key, widget in self.current_fields.items()
        }

        try:
            self.calculate_button.setEnabled(False)
            self.statusBar().showMessage(
                "Calculation in progress..."
            )

            result = self.application_service.run_calculation(
                calculation_key,
                values,
                save_history=True,
            )

            self.last_calculation = result
            self.report_button.setEnabled(True)

            self.result_output.setPlainText(
                json.dumps(
                    result,
                    indent=4,
                    ensure_ascii=False,
                    default=str,
                )
            )

            self.statusBar().showMessage(
                "Calculation completed and history recorded."
            )

        except Exception as exc:
            QMessageBox.critical(
                self,
                "Calculation Error",
                str(exc),
            )
            self.statusBar().showMessage(
                "Calculation failed."
            )

        finally:
            self.calculate_button.setEnabled(True)

    # --------------------------------------------------
    # PDF REPORT
    # --------------------------------------------------

    def _generate_report(self):
        if not self.last_calculation:
            return

        try:
            report = self.application_service.generate_report(
                self.last_calculation,
                title=(
                    self.last_calculation.get(
                        "calculation_name",
                        "Engineering Calculation Report",
                    )
                ),
            )

            QMessageBox.information(
                self,
                "PDF Report",
                "PDF report generated successfully:\n\n"
                + report["report_path"],
            )

        except Exception as exc:
            QMessageBox.critical(
                self,
                "Report Error",
                str(exc),
            )

    # --------------------------------------------------
    # APPLICATION STYLE
    # --------------------------------------------------

    def _apply_style(self):
        self.setStyleSheet("""
            QMainWindow {
                background: #F3F6FA;
            }

            #sidebar {
                background: #172B4D;
            }

            #brand {
                color: white;
                font-size: 19px;
                font-weight: bold;
            }

            #sidebarVersion, #sidebarFooter {
                color: #B8C7DB;
                font-size: 10px;
            }

            #navButton {
                color: white;
                text-align: left;
                padding: 10px;
                border: none;
                border-radius: 5px;
                background: transparent;
            }

            #navButton:hover {
                background: #29466F;
            }

            #pageTitle {
                color: #172B4D;
                font-size: 23px;
                font-weight: bold;
            }

            #subtitle {
                color: #718096;
                font-size: 12px;
            }

            #sectionTitle {
                color: #263D5B;
                font-size: 14px;
                font-weight: bold;
            }

            #panel, #statCard, #infoPanel {
                background: white;
                border: 1px solid #DDE4ED;
                border-radius: 7px;
                padding: 12px;
            }

            #cardHeading {
                color: #718096;
                font-size: 10px;
                font-weight: bold;
            }

            #cardValue {
                color: #1D3557;
                font-size: 25px;
                font-weight: bold;
            }

            QPushButton {
                background: #245A9B;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 11px 15px;
                font-weight: bold;
            }

            QPushButton:hover {
                background: #174477;
            }

            QPushButton:disabled {
                background: #AAB7C5;
            }

            QComboBox, QDoubleSpinBox {
                background: white;
                border: 1px solid #CBD5E0;
                border-radius: 4px;
                padding: 6px;
                min-height: 22px;
            }

            QTextEdit {
                background: white;
                border: 1px solid #DDE4ED;
                border-radius: 5px;
                padding: 8px;
                font-family: Consolas;
                font-size: 11px;
            }

            QStatusBar {
                background: #E8EEF5;
                color: #42536A;
            }
        """)
