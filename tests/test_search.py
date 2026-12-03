from classical_ai.problems.taquins import Taquins_Pb
from classical_ai.search.uninformed import bfs, dfs, ucs, ids
from classical_ai.search.heuristic import a_star, greedybfs
import pytest

@pytest.fixture
def model_search_taquins():
    start_state = (5, 2, 3, 4, 1, 6, 8, 0, 7)
    problem = Taquins_Pb(start_state)

    yield problem


def test_bfs(model_search_taquins):
    problem = model_search_taquins
    solution = bfs(problem)
    assert solution.current_state == (1, 2, 3, 4, 5, 6, 7, 8, 0)

def test_dfs(model_search_taquins):
    problem = model_search_taquins
    solution = dfs(problem)
    assert solution.current_state == (1, 2, 3, 4, 5, 6, 7, 8, 0)

def test_ucs(model_search_taquins):
    problem = model_search_taquins
    solution = ucs(problem)
    assert solution.current_state == (1, 2, 3, 4, 5, 6, 7, 8, 0)

def test_a_star(model_search_taquins):
    problem = model_search_taquins
    solution = a_star(problem)
    assert solution.current_state == (1, 2, 3, 4, 5, 6, 7, 8, 0)

def test_ids(model_search_taquins):
    problem = model_search_taquins
    solution = ids(problem)
    assert solution.current_state == (1, 2, 3, 4, 5, 6, 7, 8, 0)


def test_greedybfs(model_search_taquins):
    problem = model_search_taquins
    solution = greedybfs(problem)
    assert solution.current_state == (1, 2, 3, 4, 5, 6, 7, 8, 0)