import csv

from PyQt6.QtWidgets import *

from gui import *


class Logic(QMainWindow, Ui_MainWindow):


    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.read_grades()
        self.save_file = 'gradebook.csv'
        self.combo_attempts.currentIndexChanged.connect(lambda : self.update_combo())
        self.button_save.clicked.connect(lambda : self.write_grade())

    def update_combo(self):
        self.combo_index = self.combo_attempts.currentIndex()

        if self.combo_index == 0:
            self.input_score2.setEnabled(False)
            self.input_score3.setEnabled(False)
            self.input_score4.setEnabled(False)

            self.label_score2.setEnabled(False)
            self.label_score3.setEnabled(False)
            self.label_score4.setEnabled(False)

        else:
            self.input_score2.setEnabled(True)
            self.label_score2.setEnabled(True)

            if self.combo_index == 1:
                self.input_score3.setEnabled(False)
                self.input_score4.setEnabled(False)

                self.label_score3.setEnabled(False)
                self.label_score4.setEnabled(False)


            else:
                self.input_score3.setEnabled(True)
                self.label_score3.setEnabled(True)

                if self.combo_index == 2:
                    self.input_score4.setEnabled(False)
                    self.label_score4.setEnabled(False)

                else:
                    self.input_score4.setEnabled(True)
                    self.label_score4.setEnabled(True)
            


    def read_grades(self):

        self.data = {}

        try:
            with open("gradebook.csv") as file:
                reader = csv.reader(file)

                for row in reader:
                    if row[0] == 'Assignment Name':
                        entry_assignment = row[1]
                        entry_max_score = int(row[3])
                        self.data[entry_assignment] = {'Max Score' : entry_max_score}
                        continue

                    self.data[entry_assignment][row[0]] = row[1:]

        except FileNotFoundError:
            font = QtGui.QFont()
            font.setItalic(True)
            self.label_info.setFont(font)
            self.label_info.setStyleSheet('')
            self.label_info.setText('No gradebook found.\nWill create new file upon saving.')


    def read_input(self):
        self.name = self.input_name.text() #FIXME: NAME RULES

        self.assignment = self.input_assignment.text()
        self.max_score = int(self.input_max_score.text())

        self.score1 = int(self.input_score1.text()) #FIXME: RAISE VALUEERROR

        self.combo_index = self.combo_attempts.currentIndex()
        if self.combo_index > 0:
            self.score2 = int(self.input_score2.text())

            if self.combo_index > 1:
                self.score3 = int(self.input_score3.text())

                if self.combo_index == 3:
                    self.score4 = int(self.input_score4.text())
                else:
                    self.score4 = '-'

            else:
                self.score3 = '-'
                self.score4 = '-'

        else:
            self.score2 = '-'
            self.score3 = '-'
            self.score4 = '-'

        self.scores = [self.score1, self.score2, self.score3, self.score4]
        scores_check = [num for num in self.scores if type(num) == int]
        self.best_score = max(scores_check)
        self.percentage = f'{self.best_score / self.max_score * 100:.2f}%'


    def write_grade(self):
        self.read_input()
        self.read_grades()

        if self.assignment in self.data and self.data[self.assignment]['Max Score'] != self.max_score:
            for student in self.data[self.assignment]:
                if student == 'Max Score':
                    continue
                else:
                    self.data[self.assignment][student][5] = f'{self.data[self.assignment][student][4] / self.max_score * 100:.2f}%'
        elif self.assignment not in self.data:
            self.data[self.assignment] = {}

        self.data[self.assignment]['Max Score'] = self.max_score
        self.data[self.assignment][self.name] = [self.score1, self.score2, self.score3, self.score4, self.best_score, self.percentage]

        with open(self.save_file, 'w', newline='') as file:
            writer = csv.writer(file)

            for assignment, details in self.data.items():
                assignment_header = ['Assignment Name', assignment, 'Max Score', details['Max Score']]
                writer.writerow(assignment_header)

                for student, grade in details.items():
                    if student == 'Max Score':
                        continue
                    else:
                        grade.insert(0, student)
                        writer.writerow()
