from classical_ai.problems.taquins import Taquins_Pb
from classical_ai.search.uninformed import bfs, dfs, ucs, ids
from classical_ai.search.heuristic import a_star, greedybfs
import matplotlib.pyplot as plt

def test_bfs_taquins():
    start_state = (5, 2, 3, 4, 1, 6, 8, 0, 7)
    problem = Taquins_Pb(start_state)

    algos = ["BFS", "DFS", "UCS", "A*", "IDS", "Greedy BFS"]
    lengths = [bfs(problem).acc_cost, dfs(problem).acc_cost, ucs(problem).acc_cost, a_star(problem).acc_cost, ids(problem).acc_cost, greedybfs(problem).acc_cost]
    nodes_explored = []
    plt.figure(figsize=(9, 5))
    barres = plt.bar(algos, lengths, color="#3b82f6", width=0.6)
    plt.title("Problème des taquins : Comparatif des longueurs de chemins trouvés", fontsize=14, fontweight="bold")
    plt.xlabel("Algorithme")
    plt.ylabel("Longueur (nombre noeuds)")
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.bar_label(barres, padding=3)
    plt.tight_layout()
    plt.show()


test_bfs_taquins()