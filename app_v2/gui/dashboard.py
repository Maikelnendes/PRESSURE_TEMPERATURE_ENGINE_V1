from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QFrame, QGridLayout
)
from PyQt5.QtCore import Qt


class Dashboard(QWidget):
    def __init__(self, calculation_count=0, fluid_count=0):
        super().__init__()
        self.setObjectName("dashboard")

        layout = QVBoxLayout(self)
        layout.setSpacing(15)

        title = QLabel("ENGINEERING DASHBOARD")
        title.setObjectName("pageTitle")

        subtitle = QLabel(
            "Pressure & Temperature Engineering Application | V2.0"
        )
        subtitle.setObjectName("subtitle")

        layout.addWidget(title)
        layout.addWidget(subtitle)

        grid = QGridLayout()
        grid.setSpacing(12)

        cards = [
            ("CALCULATION ENGINES", str(calculation_count)),
            ("FLUID PROPERTY ENGINES", str(fluid_count)),
            ("APPLICATION VERSION", "V2.0"),
        ]

        for index, (heading, value) in enumerate(cards):
            card = QFrame()
            card.setObjectName("statCard")

            card_layout = QVBoxLayout(card)

            heading_label = QLabel(heading)
            heading_label.setObjectName("cardHeading")

            value_label = QLabel(value)
            value_label.setObjectName("cardValue")

            card_layout.addWidget(heading_label)
            card_layout.addWidget(value_label)

            grid.addWidget(card, 0, index)

        layout.addLayout(grid)

        information = QLabel(
            "Welcome to Pressure Temperature Engine V2.0.\n"
            "Select the Calculation Workspace to start an engineering calculation."
        )
        information.setObjectName("infoPanel")
        information.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)

        layout.addWidget(information)
        layout.addStretch()
