from abc import ABC, abstractmethod

class Game(ABC):
    def __init__(self, init_state):
        self.init_state = init_state

    @abstractmethod
    def to_move(self, state):
        """
        Renvoie le joueur qui a la main dans l'etat passé en paramètre <--- temporaire
        """
        pass

    @abstractmethod
    def actions(self, state):
        """
            Renvoie les actions possibles dans l'etat <--- temporaire
        """
        pass

    @abstractmethod
    def transition(self, state, action):
        pass

    @abstractmethod
    def is_terminal(self, state) -> bool:
        pass

    @abstractmethod
    def utility(self,state, player):
        """retourne la val d'un etat terminal pour un joueur donné <--- temporaire"""
        pass

    def is_valid_action(self, state, action) -> bool:
        """Vérifie si l'action est légale dans l'état donné."""
        return action in self.actions(state)


