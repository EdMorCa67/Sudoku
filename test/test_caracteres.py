from src.checkSudoku import checkSudoku
import pytest


caracteres = [['a', 'b', 'c'],
              ['b', 'c', 'a'],
              ['c', 'a', 'b']]

@pytest.mark.test_caracteres
checkSudoku.caracteres,False



