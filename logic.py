import csv
from re import search

from PyQt6.QtWidgets import *

from grading import get_letter
from gui import *


class Logic(QMainWindow, Ui_MainWindow):
    '''
    Logic object for gradebook gui
    '''


    def __init__(self) -> None:
        super().__init__()
        self.setupUi(self)

        self.initialize = True
        self.read_grades() # Initialize data
        self.save_file = 'gradebook.csv'
        self.update_combo_assignments()
        self.update_combo_students()
        self.initialize = False
        self.editing = False

        self.combo_attempts.currentIndexChanged.connect( # Check number of attempts
            lambda : self.update_combo_attempts() 
        ) 
        self.button_save.clicked.connect(lambda : self.write_grade()) # Save Button to CSV
        self.combo_assignment.currentIndexChanged.connect( # Check selected assignment
            lambda : self.load_assignment()
        )
        self.combo_assignment.currentIndexChanged.connect(
            lambda : self.load_student()
        )
        self.combo_student.currentIndexChanged.connect( # Check selected student
            lambda : self.load_student()
        )
        self.button_edit.clicked.connect(lambda : self.edit_entry())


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
        2) student dictionary called self.students
        '''

        self.data = {}
        self.students = {'Total Points' : 0}

        try:
            # Read CSV
            with open("gradebook.csv") as file:
                reader = csv.reader(file)

                for row in reader:
                    # Assignment Information
                    if row[0] == 'Assignment Name':
                        entry_assignment = row[1]
                        entry_max_score = int(row[3])
                        self.data[entry_assignment] = {
                            'Max Sc0re' : entry_max_score,
                            'T0p Score' : 0
                            }
                        self.students['Total Points'] += entry_max_score
                        continue
                    
                    # Student Information
                    student = row[0]
                    grades = [num if (num == 'EC') or (num == '--') else float(num) for num in row[1:]]
                    self.data[entry_assignment][student] = grades
                    best_score = float(row[5])
                    self.data[entry_assignment]['T0p Score'] = max(self.data[entry_assignment]['T0p Score'], best_score)
                    if student in self.students:
                        self.students[student] += float(best_score)
                    else:
                        self.students[student] = float(best_score)
                    

        except FileNotFoundError:
            font = QtGui.QFont()
            font.setItalic(True)
            self.label_info.setFont(font)
            self.label_info.setStyleSheet('')
            self.label_info.setText('No gradebook found.\nWill create new file upon saving.')
            self.students = {'Total Points' : 0}


    def read_input(self) -> None:
        '''
        Reads the inputs in the GUI and stores the data. 

        :raises TypeError: If name is empty or contains a digit 
        :raises TypeError: If assignment is empty
        :raises TypeError: If max score is empty
        :raises ValueError: If max score is not positive int
        :raises ValueError: If input scores are not positive (aggresively handled)
        :raises ValueError: If Input scores are greater than the max score
        '''
        # Check and save assignment input
        self.assignment = self.input_assignment.text().strip()
        if len(self.assignment) == 0:
            self.error_text = 'Input Assignment Name'
            self.input_assignment.setFocus()
            raise TypeError()
        
        assignment = self.assignment.split()
        assignment = [word.title() if word[0].isalpha() else word for word in assignment[:]]
        self.assignment = ' '.join(assignment)

        # Check and save max score input
        self.max_score = self.input_max_score.text()
        if len(self.max_score) == 0:
            self.error_text = 'Input Max Score. Use 0 for Extra Credit.'
            self.input_max_score.setFocus()
            raise TypeError()

        try:
            self.max_score = int(self.max_score)
            if self.max_score < 0:
                raise ValueError

        except ValueError:
            self.error_text = 'Invalid Max Score Input'
            self.input_max_score.setFocus()
            raise ValueError
        
        if self.max_score == self.students['Total Points'] == 0:
            self.error_text = 'Add Assignments Before Extra Credit'
            self.input_assignment.setFocus()
            raise ValueError

        # Check and save name input
        self.name = self.input_name.text().strip()
        if len(self.name) == 0:
            self.error_text = 'Input Student Name'
            self.input_name.setFocus()
            raise TypeError()

        if search(r'\d', self.name):
            self.error_text ='Invalid Name Input'
            self.input_name.setFocus()
            raise TypeError()

        ' '.join(self.name.split())
        self.name = self.name.title()

        # Check and save score inputs
        self.score1 = self.input_score1.text().strip()

        try:
            self.score1 = float(self.score1)

        except ValueError:
            self.error_text = 'Invalid Score 1 Input'
            self.input_score1.setFocus()
            raise ValueError

        else:
            if self.score1 < 0:
                self.error_text = 'NO NEGATIVE SCORES.\nYOU ARE A VILE CREATURE.'
                self.input_score1.setFocus()
                raise ValueError

        if self.combo_attempts.currentIndex() > 0:
            self.score2 = self.input_score2.text().strip()
            try:
                self.score2 = float(self.score2)

            except ValueError:
                self.error_text = 'Invalid Score 2 Input'
                self.input_score2.setFocus()
                raise ValueError

            else:
                if self.score2 < 0:
                    self.error_text = 'NO NEGATIVE SCORES.\nYOU ARE A VILE CREATURE.'
                    self.input_score2.setFocus()
                    raise ValueError

            if self.combo_attempts.currentIndex() > 1:
                self.score3 = self.input_score3.text().strip()
                try:
                    self.score3 = float(self.score3)

                except ValueError:
                    self.error_text = 'Invalid Score 3 Input'
                    self.input_score3.setFocus()
                    raise ValueError

                else:
                    if self.score3 < 0:
                        self.error_text = 'NO NEGATIVE SCORES.\nYOU ARE A VILE CREATURE.'
                        self.input_score3.setFocus()
                        raise ValueError

                if self.combo_attempts.currentIndex() == 3:
                    self.score4 = self.input_score4.text().strip()
                    try:
                        self.score4 = float(self.score4)

                    except ValueError:
                        self.error_text = 'Invalid Score 4 Input'
                        self.input_score4.setFocus()
                        raise ValueError

                    else:
                        if self.score4 < 0:
                            self.error_text = 'NO NEGATIVE SCORES.\nYOU ARE A VILE CREATURE.'
                            self.input_score4.setFocus()
                            raise ValueError
                else:
                    self.score4 = '--'

            else:
                self.score3 = '--'
                self.score4 = '--'

        else:
            self.score2 = '--'
            self.score3 = '--'
            self.score4 = '--'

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
        try:
            self.read_input()

        except TypeError:
            font = QtGui.QFont()
            font.setBold(True)
            self.label_info.setFont(font)
            self.label_info.setStyleSheet('color: red')
            self.label_info.setText(self.error_text)
            return
        
        except ValueError:
            font = QtGui.QFont()
            font.setBold(True)
            self.label_info.setFont(font)
            self.label_info.setStyleSheet('color: red')
            self.label_info.setText(self.error_text)
            return

        self.read_grades()

        if not (self.name in self.students):
            self.combo_student.addItem(self.name)

        # Check if assignment max score is updated
        if self.assignment in self.data:
            stored_max = self.data[self.assignment]['Max Sc0re']
            if stored_max != self.max_score:
                for student in self.data[self.assignment]:
                    if student == 'Max Sc0re':
                        self.data[self.assignment][student] = self.max_score
                    elif self.max_score > 0:
                        percentage = self.data[self.assignment][student][4] / self.max_score * 100
                        self.data[self.assignment][student][5] = percentage
                    else:
                        self.data[self.assignment][student][5] = 'EC'
        else:
            self.data[self.assignment] = {}
            self.combo_assignment.addItem(self.assignment)

        self.data[self.assignment]['Max Sc0re'] = self.max_score
        self.data[self.assignment][self.name] = [self.score1, self.score2, self.score3, self.score4, self.best_score, self.percentage]

        with open(self.save_file, 'w', newline='') as file:
            writer = csv.writer(file)

            for assignment, details in self.data.items():
                assignment_header = ['Assignment Name', assignment, 'Max Sc0re', details['Max Sc0re']]
                writer.writerow(assignment_header)

                for student, grade in details.items():
                    if student == 'Max Sc0re' or student == 'T0p Score':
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
        self.input_name.setFocus()
        self.load_assignment()
        self.load_student()


    def update_combo_assignments(self) -> None:
        if self.initialize:
            for assignment in self.data:
                self.combo_assignment.addItem(assignment)
        
        else:
            self.combo_assignment.addItem(self.assignment)


    def update_combo_students(self):
        if self.initialize:
            for student in self.students:
                if student == 'Total Points':
                    continue
                else:
                    self.combo_student.addItem(student)
        
        else:
            self.combo_student.addItem(self.name)


    def load_assignment(self) -> None:
        '''
        Display assignment stats under the associated drop down
        '''
        self.read_grades()
        if self.combo_assignment.currentIndex() == 0:
            self.label_assignment_details.setText('')
            self.button_edit.setEnabled(False)

        else:
            self.button_edit.setEnabled(True)
            self.selected_assignment = self.combo_assignment.currentText()
            num_students = len(self.data[self.selected_assignment]) - 2
            class_points = 0

            for student in self.data[self.selected_assignment]:
                if student == 'Max Sc0re':
                    self.selected_max_score = self.data[self.selected_assignment]['Max Sc0re']

                elif student != 'T0p Score':
                    best_score = self.data[self.selected_assignment][student][4]
                    class_points += float(best_score)

            average_score = class_points / num_students if num_students > 0 else 0

            if self.selected_max_score > 0:
                fraction = f'{average_score:.1f}/{self.selected_max_score}'
                percent = f'{average_score / self.selected_max_score * 100:.2f}%'
                
            else:
                fraction = f'+{average_score:.1f}'
                percent = 'EC'
            self.label_assignment_details.setText(
                f'Assignment: {self.selected_assignment}\n'
                f'Average Score: {fraction} ({percent})\n'
                '(Does not Include Missing Assignments)'
            )


    def load_student(self) -> None:
        '''
        Display student grade information when selected in the drop down menu
        '''
        self.read_grades()
        if self.combo_student.currentIndex() == 0:
            self.label_student_info.setText('')
        else:
            self.selected_student = self.combo_student.currentText()
            max_points = self.students['Total Points']
            percent = float(self.students[self.selected_student]) / max_points
            current_grade = f'{percent * 100:.2f}% ({get_letter(percent)})'
            student_info = f'Name: {self.selected_student}\nCurrent Grade: {current_grade}\n'

            if self.combo_assignment.currentIndex() != 0:
                max_score = self.data[self.selected_assignment]['Max Sc0re']
                student_assignment_info = f'{self.selected_assignment} ({max_score} Points): '

                if self.selected_student in self.data[self.selected_assignment]:
                    is_missing = False
                    scores = self.data[self.selected_assignment][self.selected_student]
                    

                    for score in scores[:4] + scores[5:]:
                        if type(score) == str:
                            student_assignment_info += f'{score} '
                        else: 
                            student_assignment_info += f'{score:.2f} '
                
                else:
                    is_missing = True
                    student_assignment_info = f'{self.selected_assignment} ({max_score} Points): Missing!'
                
                student_info += student_assignment_info[:-1]
                if not is_missing:
                    student_info += '%' 
            self.label_student_info.setText(student_info)


    def edit_entry(self) -> None:
        '''
        Edit assignment/student entries shown from drop down menus
        '''
        self.editing = True
        
        self.label_info.setStyleSheet('')
        font = QtGui.QFont()
        font.setItalic(True)
        self.label_info.setFont(font)
        self.label_info.setText('EDITING ENTRY')

        self.input_assignment.setText(self.selected_assignment)
        self.input_max_score.setText(str(self.selected_max_score))

        if self.combo_student.currentIndex() != 0:
            self.input_name.setText(self.selected_student)
            

            self.combo_attempts.setCurrentIndex(0)

            self.input_score1.setText('')
            self.input_score2.setText('')
            self.input_score3.setText('')
            self.input_score4.setText('')

            if self.selected_student in self.data[self.selected_assignment]:
                attempts = []
                for score in self.data[self.selected_assignment][self.selected_student][0:4]:
                    if type(score) == float:
                        attempts.append(score)


                if len(attempts) >= 1:
                    self.combo_attempts.setCurrentIndex(0)
                    self.input_score1.setText(str(attempts[0]))
                if len(attempts) >= 2:
                    self.combo_attempts.setCurrentIndex(1)
                    self.input_score2.setText(str(attempts[1]))
                if len(attempts) >= 3:
                    self.combo_attempts.setCurrentIndex(2)
                    self.input_score2.setText(str(attempts[2]))
                if len(attempts) == 4:
                    self.combo_attempts.setCurrentIndex(3)
                    self.input_score2.setText(str(attempts[3]))

        if self.editing:        
            if int(self.input_max_score.text()) != self.selected_max_score:
                if len(self.input_max_score.text()) == 0:
                    self.error_text = 'Input Max Score. Use 0 for Extra Credit.'
                    font = QtGui.QFont()
                    font.setBold(True)
                    self.label_info.setFont(font)
                    self.label_info.setStyleSheet('color: red')
                    self.label_info.setText(self.error_text)
                    self.read_grades()
                    self.input_max_score.setFocus()

                if int(self.input_max_score.text()) < 0:
                    self.error_text = 'Max Score Must be Positive'
                    font = QtGui.QFont()
                    font.setBold(True)
                    self.label_info.setFont(font)
                    self.label_info.setStyleSheet('color: red')
                    self.label_info.setText(self.error_text)
                    self.read_grades()
                    self.input_max_score.setFocus()

                self.data[self.selected_assignment]['Max Sc0re'] = int(self.input_max_score.text())

            assignment = self.input_assignment.text().strip()
            if len(assignment) == 0:
                self.error_text = 'Input Assignment Name'
                font = QtGui.QFont()
                font.setBold(True)
                self.label_info.setFont(font)
                self.label_info.setStyleSheet('color: red')
                self.label_info.setText(self.error_text)
                self.read_grades()
                self.input_max_score.setFocus()

            assignment = assignment.split()
            assignment = [word.title() if word[0].isalpha() else word for word in assignment[:]]
            assignment = ' '.join(assignment)
            
            if assignment != self.selected_assignment:
                self.data[assignment] = self.data[self.selected_assignment]

            del self.data[self.selected_assignment]
        
