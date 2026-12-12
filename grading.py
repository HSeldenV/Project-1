def get_letter(percentage : float) -> str:
    '''
    Take a percentage as a decimal and return a letter grade i.e. get_letter(0.85) -> 'B'

    :param percentage: Percent grade as a decimal
    :type percentage: float
    :return: Letter grade
    '''
    percentage *= 100

    if percentage >= 97:
        letter = 'A+'
    elif percentage >= 93:
        letter = 'A'
    elif percentage >= 90:
        letter = 'A-'
    elif percentage >= 87:
        letter = 'B+'
    elif percentage >= 83:
        letter = 'B'
    elif percentage >= 80:
        letter = 'B-'
    elif percentage >= 77:
        letter = 'C+'
    elif percentage >= 73:
        letter = 'C'
    elif percentage >= 70:
        letter = 'C-'
    elif percentage >= 67:
        letter = 'D+'
    elif percentage >= 63:
        letter = 'D'
    elif percentage >= 60:
        letter = 'D-'
    else:
        letter = 'F'

    return letter