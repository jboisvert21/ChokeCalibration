from core.solvers import ( return_pwf_estimates, fit_polynomial )
from core.utils import resource_path
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QListWidget, QStackedWidget, QToolBar, QStatusBar,
    QLineEdit, QFormLayout, QMessageBox, QScrollArea
)
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt, Slot
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
import numpy as np


def coeff_calculation(target_p, target_d):
    pwf_est = return_pwf_estimates(target_d)
    coeffs = [0.75, 0.8, 0.84, 0.9, 1.0]
    print(pwf_est)

    poly = fit_polynomial(pwf_est, coeffs)

    x = np.linspace(6000, 8500, 200)
    y = poly(x)

    print(poly(x))

    return x, y

def bean_conversion(force):
    return np.sqrt(force) * 11.72


class PlotCanvas(FigureCanvasQTAgg):
    def __init__(self):
        self.fig = Figure(figsize=(7, 4))
        super().__init__(self.fig)
        self.ax = self.fig.add_subplot(111)
        self.ax.grid(True)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Choke Calibration")
        self.setMinimumSize(1100, 700)

        container = QWidget()
        main_layout = QHBoxLayout(container)

        self.sidebar = QListWidget()
        self.sidebar.addItems([
            "Introduction",
            "Choke Size",
            "Correction Coefficient Calibration",
            "Information",
            # "Settings",
        ])
        self.sidebar.currentRowChanged.connect(self.change_page)
        self.sidebar.setMaximumWidth(300)
        self.sidebar.setMinimumWidth(200)

        self.pages = QStackedWidget()
        self.pages.addWidget(self.build_intro_page())
        self.pages.addWidget(self.build_coeff_page())
        self.pages.addWidget(self.build_poly_page())
        self.pages.addWidget(self.build_info_page())

        main_layout.addWidget(self.sidebar)
        main_layout.addWidget(self.pages, stretch=1)

        self.setCentralWidget(container)

        # Toolbar
        toolbar = QToolBar("Main Toolbar")
        toolbar.setMovable(False)
        self.addToolBar(toolbar)

        self.status = QStatusBar()
        self.setStatusBar(self.status)

    def build_intro_page(self):
        page = QWidget()
        page_layout = QVBoxLayout(page)
        page_layout.setContentsMargins(0, 0, 0, 0)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(40, 40, 40, 40)
        content_layout.setSpacing(20)

        title = QLabel("<h1><b>Introduction</b></h1>")
        title.setAlignment(Qt.AlignCenter)
        title.setWordWrap(True)
        content_layout.addWidget(title)

        body_text = (
            "This program is designed specifically to be used in tandem with Whitson for gradient calculations used in nodal analysis. "
            "These calculations require a choke coefficient which is described by Whitson as \"a correction factor used to account for vena contracta effects and irreversible energy losses. "
            "This coefficient can be estimated using single-phase valve coefficients provided in manufacturer datasheets, or more "
            "accurately determined through field calibration with measured field data.\"\n\n"
            "The primary goal of this application is to perform the field calibration of the choke coefficient to more accurately model our pressure gradients.\n\n"
            "The model and production data used in this application are based on an unconventional gas well in the Haynesville shale with flow properties "
            "and completion design representative of a typical Haynesville well. The model was created in collaboration with, and using production data provided by "
            "Roaring Fork Energy.\n\n"
            "How to use each page:\n\n"
            "Choke Size -- Whitson requires the choke size to be provided in 1/64 in. This page provides a simple conversion from the choke flow coefficient (provided on manufaturer datasheets) "
            "to the choke size in 1/64ths, also known as the bean size. This page also contains the datasheet provided by the manufacturer of the choke used on our type well "
            "as an example, illustrating how the choke size in 1/64ths is not equivalent to the percent opening provided by the manufacturer.\n\n"
            "Correction Coefficient Calibration -- This page performs the actual calibration and takes in three values as inputs. Casing Pressure: The casing head pressure. "
            "Target Depth: This is the depth of the first perforation and the location at which the predicted bottom hole pressure will be evaluated for various choke coefficients. "
            "Target Pressure: This pressure is the current best estimate of the bottom hole pressure in the well. The model will take this value and compare it against predicted values of bottom"
            " hole pressure for various choke coefficients. This page also includes a graph of choke coefficients versus their predicted bottomhole pressures for a given target depth.\n\n"
            "Information -- This page provides information about reservoir properties and PVT properties of the type case used for building the calibration model.\n\n"
        )

        body = QLabel(body_text)
        body.setAlignment(Qt.AlignLeft | Qt.AlignTop)
        body.setWordWrap(True)
        body.setStyleSheet("font-size: 16px;")
        content_layout.addWidget(body)

        content_layout.addStretch()

        scroll.setWidget(content)

        page_layout.addWidget(scroll)

        return page


    def build_coeff_page(self):
        page = QWidget()
        layout = QHBoxLayout(page)

        left_panel = QVBoxLayout()

        form = QFormLayout()

        self.coeff_input = QLineEdit("0")

        form.addRow("Choke Flow Coefficient (Provided by manufacturer):", self.coeff_input)

        left_panel.addLayout(form)

        # Results panel
        self.c_results_label = QLabel("Results will appear here.")
        self.c_results_label.setStyleSheet("padding: 10px;")
        left_panel.addWidget(self.c_results_label)

        left_panel.addStretch()

        button_container = QWidget()
        button_layout = QHBoxLayout(button_container)
        button_layout.setAlignment(Qt.AlignCenter)

        self.left_run_button = QPushButton("Run Calculation")
        self.left_run_button.clicked.connect(self.run_calculation)

        button_layout.addWidget(self.left_run_button)
        left_panel.addWidget(button_container)

        self.placeholder = QWidget()
        self.placeholder.setMinimumWidth(100)

        layout.addLayout(left_panel, stretch=1)
        layout.addWidget(self.placeholder)

        image_container = QWidget()
        image_layout = QHBoxLayout(image_container)
        image_layout.setContentsMargins(0, 0, 70, 0) 

        # Load image
        image_label = QLabel()
        image_path = resource_path("gui/resources/manufacturersheet.png")
        pixmap = QPixmap(image_path)
        image_label.setPixmap(pixmap)
        image_label.setScaledContents(True)
        image_label.setMinimumSize(400, 300)

        image_layout.addWidget(image_label)

        layout.addWidget(image_container, stretch=0)

        return page

    def build_poly_page(self):
        page = QWidget()
        layout = QHBoxLayout(page)

        left_panel = QVBoxLayout()

        # Input fields
        form = QFormLayout()
        self.cp_input = QLineEdit("0")
        self.d_input = QLineEdit("0")
        self.p_input = QLineEdit("0")

        form.addRow("Casing Pressure (psia):", self.cp_input)
        form.addRow("Target Depth (ft):", self.d_input)
        form.addRow("Target Pressure (psia):", self.p_input)

        left_panel.addLayout(form)

        # Results panel
        self.results_label = QLabel("Results will appear here.")
        self.results_label.setStyleSheet("padding: 10px;")
        left_panel.addWidget(self.results_label)

        left_panel.addStretch()

        button_container = QWidget()
        button_layout = QHBoxLayout(button_container)
        button_layout.setAlignment(Qt.AlignCenter)

        self.left_run_button = QPushButton("Run Calculation")
        self.left_run_button.clicked.connect(self.run_calculation)
        button_layout.addWidget(self.left_run_button)
        left_panel.addWidget(button_container)

        self.canvas = PlotCanvas()

        layout.addLayout(left_panel, stretch=1)
        layout.addWidget(self.canvas, stretch=3)

        return page


    def build_info_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)

        title = QLabel("<h2>Type Well Properties at Initial Conditions</h2>")
        layout.addWidget(title)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)

        container = QWidget()
        container_layout = QVBoxLayout(container)

        variables = {
            "Reservoir Type": "Undersaturated Gas",
            "Average Reservoir Temperature (F)": "300",
            "Gas Saturation (Sg)": "100%",
            "Gas Expansion (scf/RB)": "2,163.8",
            "Gas Viscosity (cp)": "0.038",
            "Reservoir Gas Density (lbm/ft^3)": "17.082",
            "Gas Specific Gravity": "0.58",
            "Gas Flow Rate (Mscf/d)": "11,047",
            "Water Flow Rate (STB/d)": "323",
        }

        for name, desc in variables.items():
            label = QLabel(f"<b>{name}</b><br>{desc}<br><br>")
            label.setWordWrap(True)
            container_layout.addWidget(label)

        container_layout.addStretch()
        scroll.setWidget(container)
        layout.addWidget(scroll)

        return page

    def build_placeholder(self, name):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.addWidget(QLabel(f"{name} page"))
        layout.addStretch()
        return page

    @Slot(int)
    def change_page(self, index):
        self.pages.setCurrentIndex(index)
        self.status.showMessage(f"Switched to {self.sidebar.item(index).text()}")


    @Slot()
    def run_calculation(self):
        current_page = self.sidebar.currentRow()
        print(self.sidebar.currentRow())

        if current_page == 1:
            self.calculate_bean()
        elif current_page == 2:
            self.calculate_curve()

    def calculate_curve(self):
        try:
            target_p = float(self.p_input.text())
            target_d = float(self.d_input.text())
        except ValueError:
            QMessageBox.warning(self, "Invalid Input", "Please enter numeric values.")
            return

        x, y = coeff_calculation(target_p, target_d)
        pwf_est = return_pwf_estimates(target_d)
        coeffs = [0.75, 0.8, 0.84, 0.9, 1.0]

        poly = fit_polynomial(pwf_est, coeffs)
        coeff_result = poly(target_p)

        self.canvas.ax.clear()
        self.canvas.ax.plot(x, y)
        self.canvas.ax.plot(target_p, coeff_result, 'ro', markersize=8)
        self.canvas.ax.set_title(f'Correction Factor vs Predicted BHP at {target_d} ft')
        self.canvas.ax.set_xlabel("Predicted BHP (psia)")
        self.canvas.ax.set_ylabel("Choke Correction Factor")
        self.canvas.ax.grid(True)
        self.canvas.draw()

        self.results_label.setText(
            f"<b>Results:</b><br>"
            f"\n Calibrated Coefficient: {coeff_result:.6f}<br>"
            f"At p = {target_p:.3f} psia, "
            f"MD = {target_d:.3f} ft"
        )

        self.status.showMessage("Curve fit complete!")

    def calculate_bean(self):
        try:
            force = float(self.coeff_input.text())
        except ValueError:
            QMessageBox.warning(self, "Invalid Input", "Please enter numeric values.")
            return

        bean_size = bean_conversion(force)
        self.c_results_label.setText(
            f"<b>Results:</b><br>"
            f"Bean size: {bean_size}"
        )

        self.status.showMessage("Bean calculation complete!")

# Entry Point
def run_app():
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()