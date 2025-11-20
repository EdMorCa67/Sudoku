def checkColumnas(sudoku):

    n = len(sudoku)
    
    for col in range(n):  # Recorremos cada columna
        number_count = {}
        for row in range(n):
            number = sudoku[row][col]
            
            if number not in number_count:
                number_count[number] = 1           #si no está en la lista, lo añades con valor 1 (1:1)
            else:
                number_count[number] += 1           #si ya está, le sumas 1 al valor. (1:2)
            
            if number_count[number] > 1:            #si ya apareció antes, mueres.
                return False
                
    return True  


