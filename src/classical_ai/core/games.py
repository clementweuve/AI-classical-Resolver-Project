from abc import ABC, abstractmethod

class Game(ABC):
    def __init__(self, init_state):
        self.init_state = init_state

    @abstractmethod
    def to_move(self, state):
        """
        Returns the player who has control in the state passed as a parameter.

        Args:
            state : the current game state
        """
        pass

    @abstractmethod
    def actions(self, state):
        """
            Returns the set of possible actions in a state passed as a parameter.

            Args:
                state : the current game state

        """
        pass

    @abstractmethod
    def transition(self, state, action):
        """
            Returns the state resulting from an initial state and an action

            Args:
                state : the current game state
                action : the chosen action
        
        """
        pass

    @abstractmethod
    def is_terminal(self, state) -> bool:
        """
            Returns a boolean indicating whether the state passed as a parameter is a final state of the game.

            Args:
                state : the current game state
            
            Returns:
                a boolean (true means that the state is a final state)
        
        
        """
        pass

    @abstractmethod
    def utility(self,state, player)->int:
        """Returns the relative utility of a state for a given player

            Args:
                state : the current game state
                player : the player for whom the utility of a game is calculated
        
        """
        pass

    def is_valid_action(self, state, action) -> bool:
        """Vérifie si l'action est légale dans l'état donné."""
        return action in self.actions(state)


