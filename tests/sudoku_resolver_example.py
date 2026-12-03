from classical_ai.problems.sudoku import Sudoku
from classical_ai.csp.solvers import backtracking_exploration


def test_BacktrackingTrueSudoku():
    """
    Test sur un sudoku niveau extreme pris de sudoku.com :
    __________________
    |?,9,1|?,?,?|?,7,?|
    |3,?,?|?,?,?|?,?,6|
    |7,?,?|?,4,?|?,?,?|
    |-----------------|
    |?,?,?|1,?,?|?,?,5|
    |?,6,?|?,?,8|?,3,?|
    |5,3,?|?,?,?|2,?,9|
    |-----------------|
    |?,?,?|?,?,7|5,?,?|
    |?,8,?|?,?,?|?,4,2|
    |?,?,4|6,?,?|?,?,?|
    ‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾
    """
    

    vars = [x for x in range(0,81)]

    domains={}
    for v in vars:
        domains[v] = [x for x in range(1, 10)]

    neighbors={}
    for i in range(0,81):
        tab=[]
        l = i // 9
        c = i % 9
        for col in range(0, 9): #meme ligne
            if (9*l+col != i):
                tab.append(9*l+col)
        for line in range(0, 9): #meme colonne
            v = 9*line + c
            if (v not in tab and v!=i):
                tab.append(v)

        l = (l // 3)*3
        c = (c // 3)*3
        for col in range(0,3):
            for line in range(0,3):
                v = 9*(l+line) + c + col
                if (v not in tab and v!=i):
                    tab.append(v)
        neighbors[i] = tab

    domains[1]=[9]
    domains[2]=[1]
    domains[7]=[7]
    domains[9]=[3]
    domains[17]=[6]
    domains[18]=[7]
    domains[22]=[4]
    domains[30]=[1]
    domains[35]=[5]
    domains[37]=[6]
    domains[41]=[8]
    domains[43]=[3]
    domains[45]=[5]
    domains[46]=[3]
    domains[51]=[2]
    domains[53]=[9]
    domains[59]=[7]
    domains[60]=[5]
    domains[64]=[8]
    domains[70]=[4]
    domains[71]=[2]
    domains[74]=[4]
    domains[75]=[6]
    csp = Sudoku(vars, domains, neighbors)
    result = backtracking_exploration(csp)

    print("Etat final : ")
    print("_____________________________________")
    for i in range(0,9):
        for j in range(0,8):
            print("|", result[j+9*i], end=" ")
        print("|", result[8+9*i], "|")
        if (i % 3 == 2):
            print("|———————————+———————————+———————————|")
        else:
            print("|-----------|-----------|-----------|")

test_BacktrackingTrueSudoku()