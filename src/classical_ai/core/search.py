from abc import ABC, abstractmethod
from __future__ import annotations

class Problem(ABC):
    def __init__(self, init_state):
        self.init_state = init_state
        pass

    @abstractmethod
    def actions(self, state):
        pass

    @abstractmethod
    def transition(self, state, action):
        pass

    @abstractmethod
    def goal_test(self, state) -> bool:
        pass

    @abstractmethod
    def action_cost(self, first_state, action, arrived_state) -> int:
        return 1

    @abstractmethod
    def heuristique(self, state) -> int:
        return 0


class Node():
    def __init__(self, current_state, parent:Node | None = None, action=None, acc_cost:int =0, depth:int = 0):
        self.current_state = current_state
        self.parent = parent
        self.action = action
        self.acc_cost = acc_cost
        self.depth=depth
        pass

    def expansion(self, problem:Problem) -> list[Node]:
        pass

    def get_path(self):
        pass

    def __lt__(self, other:Node) -> bool:
        return self.acc_cost < other.acc_cost