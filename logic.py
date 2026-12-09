from PyQt6.QtWidgets import *
from gui import *
import csv


class Logic(QMainWindow, Ui_window):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.button_save.clicked.connect(lambda : self.submit())

    def write_grade(self):
        name = self.input_name.text()
        assignment = self.input_assignment.text()
        score1 = self.input_score1.text()

    def read_grade(self):
        pass

# TODO: check name, validation of score [0, 100], create csv row
# TODO: statistical analysis, see students, gradebook
