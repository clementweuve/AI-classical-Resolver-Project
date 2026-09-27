from __future__ import annotations
from abc import ABC, abstractmethod

class Problem(ABC):
    def __init__(self, init_state):
        self.init_state = init_state

    @abstractmethod
    def actions(self, state):
        """Search the list of possible actions from the current state based on the rules governing the problem.
        
        Args:
            state : The state from which we search for the next possible actions.

        Returns:
            A list of different possible actions.
        """
        pass

    @abstractmethod
    def transition(self, state, action):
        """Search the next state reached after doing an action from a state.
        
        Args:
            state : the current state
            action : the action chosen considering the problem

        Returns:
            a new state.
        """
        pass

    @abstractmethod
    def goal_test(self, state) -> bool:
        """Check if the state is considered as a goal regarding the problem.
        
        Args:
            state : the state checked.


        Returns:
            A boolean value. True means that the state is a goal.
        """
        pass

    @abstractmethod
    def action_cost(self, first_state, action, arrived_state) -> int:
        """Formulate the cost of an action that allows one to move from one state to another.
        
        Args:
            first state : the initial state from which the action begins
            action : the action chosen based on the problem
            arrived_state : the arrival state following the action from the previous state.


        Returns:
            A value corresponding to the cost of the action
        """
        return 1

    @abstractmethod
    def heuristique(self, state) -> float:
        """Estimates the "numerical distance" between the state being studied and the goal to be achieved.
        
        Args:
            state : the assessed state

        Returns:
            a value (lower is better)

        """
        return 0


class Node:
    def __init__(self, current_state, parent:Node | None = None, action=None, acc_cost:int =0, depth:int = 0):
        self.current_state = current_state
        self.parent = parent
        self.action = action
        self.acc_cost = acc_cost
        self.depth=depth

    def expansion(self, problem:Problem) -> list[Node]:
        """Retrieve all the children from the node.

        Args:
            problem: Problem on which the node depends.

        Returns:
            The list of children of the node.
        """
        actions = problem.actions(self.current_state)
        children = []
        for a in actions:
            new_s = problem.transition(self.current_state, a)
            act_cost = problem.action_cost(self.current_state, a, new_s)
            children.append(Node(new_s, self, a, self.acc_cost+act_cost,self.depth+1))
        return children
            

    def get_path(self):
        """Retrieves the path between the node and the initial node.
        
        Returns : 
            The list of different nodes forming the path.
        """
        if self.parent is None:
            return [self]
        else:
            return (self.parent.get_path() + [self])

    def __lt__(self, other:Node) -> bool:
        return self.acc_cost < other.acc_cost

    def is_cycle(self, state) -> bool:
        """Search for the existence of a cycle in the tree.
        
        Returns : 
            -True if a cycle is found
            -False else
        """
        current = self
        while current != None:
            if current.current_state == state:
                return True
            current = current.parent
        return False