def checkCuadrado(sudoku):

    for list in sudoku:
        if len(list) != len(sudoku):
            return False
    return True



