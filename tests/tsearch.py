from classical_ai.problems.taquins import Taquins_Pb
from classical_ai.search.uninformed import bfs, dfs, ucs, ids
from classical_ai.search.heuristic import a_star, greedybfs

def test_bfs_taquins():
    start_state = (5, 2, 3, 4, 1, 6, 8, 0, 7)
    problem = Taquins_Pb(start_state)

    solution1 = bfs(problem)
    solution2 = dfs(problem)
    solution3 = ucs(problem)
    solution4 = a_star(problem)
    solution5 = ids(problem)
    solution6 = greedybfs(problem)
    assert solution1.current_state == (1, 2, 3, 4, 5, 6, 7, 8, 0)
    assert solution2.current_state == (1, 2, 3, 4, 5, 6, 7, 8, 0)
    assert solution3.current_state == (1, 2, 3, 4, 5, 6, 7, 8, 0)
    assert solution4.current_state == (1, 2, 3, 4, 5, 6, 7, 8, 0)
    assert solution5.current_state == (1, 2, 3, 4, 5, 6, 7, 8, 0)
    assert solution6.current_state == (1, 2, 3, 4, 5, 6, 7, 8, 0)
    print("BFS : en ", solution1.acc_cost, "etapes")
    print("DFS : en ", solution2.acc_cost, "etapes")
    print("UCS : en ", solution3.acc_cost, "etapes")
    print("A* : en", solution4.acc_cost, "etapes")
    print("DFS Iteratif : en ", solution5.acc_cost, "etapes")
    print("Greedy BFS : en ", solution6.acc_cost, "etapes")


test_bfs_taquins()