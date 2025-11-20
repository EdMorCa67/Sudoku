def checkNumerosValidos(sudoku):

    if sudoku == [[]]:
        return False


    for lists in sudoku:
        for number in lists:
            if not isinstance(number, int):
                return False
    return True

        

