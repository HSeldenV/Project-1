from PyQt6.QtWidgets import *
from gui import *
import csv


class Logic(QMainWindow, Ui_window):

    FONT = QtGui.QFont()
    
    self.save_folder = 'gradebook'
    self.gradebook = self.save_folder + 'gradebook.csv'

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.button_save.clicked.connect(lambda : self.write_grade())

    def read_grades(self):
        try:
            with open("gradebook.csv") as self.file:
                self.reader = csv.Reader(self.file)
                for row in self.reader:
                    if row[0] == 'Assignment Name':
                        self.entry_assignment = row[1]
                        self.entry_max_score = row[3]
                        continue
                    self.data[self.assignment_entry][row[0]] = row[1:]
        except FileNotFoundError:
            self.label_info.setfont(self.FONT.setItalic(True))
            self.label_info.setText('No gradebook found.')

    def read_input(self):
        self.name = self.input_name.text()
        self.assignment = self.input_assignment.text()
        self.max_score = self.input_max_score.text()

        self.score1 = self.input_score1.text() #FIXME: RAISE VALUEERROR

        self.inputs = [self.assignment, self.max_score, self.name, self.score1]

        if int(self.combo_attempts) > 1:
            self.label_score2.setEnabled(True)
            self.input_score2.setEnabled(True)
            score2 = self.input_score2.text()

            if int(self.combo_attempts) > 2:
                self.label_score3.setEnabled(True)
                self.input_score3.setEnabled(True)

                if int(self.combo_attempts) == 4:
                    self.label_score4.setEnabled(True)
                    self.input_score4.setEnabled(True)
        
        return self.inputs


    def write_grade(self):
        self.read_input()


# TODO: check name, validation of score [0, 100], create csv row
# TODO: statistical analysis, see students, gradebook
