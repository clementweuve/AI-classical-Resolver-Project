from classical_ai.problems.taquins import Taquins_Pb
from classical_ai.search.uninformed import bfs, dfs

def test_bfs_taquins():
    start_state = (5, 2, 3, 4, 1, 6, 8, 0, 7)
    problem = Taquins_Pb(start_state)

    solution = bfs(problem)
    print(solution.current_state)

    assert solution.current_state == (1, 2, 3, 4, 5, 6, 7, 8, 0)


test_bfs_taquins()