import csv
from re import search

from PyQt6.QtWidgets import *

from gui import *


class Logic(QMainWindow, Ui_MainWindow):
    '''
    Logic object for gradebook gui
    '''


    def __init__(self) -> None:
        super().__init__()
        self.setupUi(self)
        self.read_grades() # Initialize data
        self.save_file = 'gradebook.csv'
        self.combo_attempts.currentIndexChanged.connect(
            lambda : self.update_combo_attempts()) # Check number of attempts
        self.button_save.clicked.connect(lambda : self.write_grade()) # Save Button to CSV


    def update_combo_attempts(self) -> None:
        '''
        Check the current selection of number of attempts, enable and
        disable inputs accordingly
        '''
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
            

    def read_grades(self) -> None:
        '''
        Read grades from the CSV save file and build 
        1) the gradebook dictionary called self.data 
        2) the list of students called self.student_list
        '''

        self.data = {}

        try:
            # Read CSV
            with open("gradebook.csv") as file:
                reader = csv.reader(file)

                for row in reader:
                    # Assignment Information
                    if row[0] == 'Assignment Name':
                        entry_assignment = row[1]
                        entry_max_score = int(row[3])
                        self.data[entry_assignment] = {'Max Score' : entry_max_score}
                        continue
                    
                    # Student Information
                    student = row[0]
                    grades = [num if type(num) == str else float(num) for num in row[1:]]
                    self.data[entry_assignment][student] = grades

        except FileNotFoundError:
            font = QtGui.QFont()
            font.setItalic(True)
            self.label_info.setFont(font)
            self.label_info.setStyleSheet('')
            self.label_info.setText('No gradebook found.\nWill create new file upon saving.')


    def read_input(self) -> None:
        '''
        Reads the inputs in the GUI and stores the data. 

        :raises TypeError: If name is empty or contains a digit 
        :raises TypeError: If assignment is empty
        :raises TypeError: If max score or scores are empty or contain a letter
        '''
        # Check and save name input
        self.name = self.input_name.text().strip()
        if len(self.name) == 0:
            raise TypeError('No Name Input')

        if search(r'\d', self.name) or len(self.name) == 0:
            raise TypeError('Digit in Name Input')

        ' '.join(self.name.split())
        self.name.title()

        # Check and save assignment input
        self.assignment = self.input_assignment.text().strip()
        if len(self.assignment) == 0:
            raise TypeError('No Assignment Input')
        
        assignment = self.assignment.split()
        assignment = [word.title() if word[0].isalpha() else word for word in assignment[:]]
        self.assignment = ' '.join(assignment)

        # Check and save max score input
        self.max_score = self.input_max_score.text()
        if len(self.max_score) == 0:
            raise TypeError('No Max Score Input. Use 0 for Extra Credit.')
        for digit in self.max_score:
            if not digit.isdigit():
                raise TypeError('Invalid Max Score Input')

        # Check and save score inputs
        self.score1 = self.input_score1.text().strip()
        if search('[a-zA-Z]', self.score1):
            raise TypeError('Invalid Score 1 Input')
        

        self.combo_index = self.combo_attempts.currentIndex()
        if self.combo_index > 0:
            self.score2 = float(self.input_score2.text())

            if self.combo_index > 1:
                self.score3 = float(self.input_score3.text())

                if self.combo_index == 3:
                    self.score4 = float(self.input_score4.text())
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
        scores_check = [num for num in self.scores if type(num) != str]
        self.best_score = max(scores_check)
        if self.max_score > 0:
            self.percentage = self.best_score / self.max_score * 100
        else:
            self.percentage = 'EC'


    def write_grade(self) -> None:
        '''
        Write grades to save file. 
        '''
        self.read_input()
        self.read_grades()

        # Check if assignment max score is updated
        if self.assignment in self.data:
            stored_max = self.data[self.assignment]['Max Score']
            if stored_max != self.max_score:
                for student in self.data[self.assignment]:
                    if student == 'Max Score':
                        self.data[self.assignment][student] = self.max_score
                    elif self.max_score > 0:
                        percentage = self.data[self.assignment][student][4] / self.max_score * 100
                        self.data[self.assignment][student][5] = percentage
                    else:
                        self.data[self.assignment][student][5] = 'EC'
        else:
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
                        writer.writerow(grade)
        
        # Reset inputs, keep assignment name and max score
        self.input_name.setText('')
        self.input_score1.setText('')
        self.input_score2.setText('')
        self.input_score3.setText('')
        self.input_score4.setText('')
        self.combo_attempts.setCurrentIndex(0)
        font = QtGui.QFont()
        font.setItalic(True)
        self.label_info.setFont(font)
        self.label_info.setStyleSheet('color:  green')
        self.label_info.setText('Save Successful')

    
    def load_student(self):
        self.read_grades()


    def load_assignment(self):
        self.read_grades()


    def edit_entry(self):
        pass
