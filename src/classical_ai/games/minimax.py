from classical_ai.core.games import Game

def decision_minimax(game:Game,state):
    """
    Decision minimax reprise du livre aima page 137 <--- temporaire
    """

    player = game.to_move(state)

    def max_value(game:Game, state):
        if game.is_terminal(state):
            return (game.utility(state, player), None)
        v = float('-inf')
        coup = None
        for act in game.actions(state):
            v2, a2 = min_value(game, game.transition(state,act))
            if v2>v:
                v,coup = v2, act
        #print("------MAX------")
        #print(state)
        #print("Coup choisi", coup)
        #print("Prochain état", game.transition(state,coup))
        return (v,coup)

    def min_value(game:Game, state):
        if game.is_terminal(state):
            return (game.utility(state, player), None)
        v = float('+inf')
        coup = None
        for act in game.actions(state):
            v2, a2 = max_value(game, game.transition(state,act))
            if v2<v:
                v,coup = v2, act
        #print("------Min------")
        #print(state)
        #print("Coup choisi", coup)
        #print("Prochain état", game.transition(state,coup))
        return (v,coup)

    v, coup = max_value(game,state)
    return coup