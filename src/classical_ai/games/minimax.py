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






def decision_minimax_alphabeta(game:Game,state):
    """
    Decision minimax reprise du livre aima page 137 <--- temporaire
    """

    player = game.to_move(state)

    def max_value(game:Game, state, alpha:float, beta:float):
        if game.is_terminal(state):
            return (game.utility(state, player), None)
        v = float('-inf')
        coup = None
        for act in game.actions(state):
            v2, a2 = min_value(game, game.transition(state,act), alpha, beta)
            if v2>v:
                v,coup = v2, act
                alpha =max(alpha, v)
            if v>=beta:
                return (v,coup)
        #print("------MAX------")
        #print(state)
        #print("Coup choisi", coup)
        #print("Prochain état", game.transition(state,coup))
        return (v,coup)

    def min_value(game:Game, state, alpha:float, beta:float):
        if game.is_terminal(state):
            return (game.utility(state, player), None)
        v = float('+inf')
        coup = None
        for act in game.actions(state):
            v2, a2 = max_value(game, game.transition(state,act), alpha, beta)
            if v2<v:
                v,coup = v2, act
            beta = min(beta,v)
            if v<=alpha:
                return (v,coup)
        #print("------Min------")
        #print(state)
        #print("Coup choisi", coup)
        #print("Prochain état", game.transition(state,coup))
        return (v,coup)

    v, coup = max_value(game,state, float('-inf'), float('+inf'))
    return coup






def decision_minimax_depthmax(game:Game,state, max_depth:int):
    """
    Decision minimax reprise du livre aima page 137 <--- temporaire
    """

    player = game.to_move(state)

    def max_value(game:Game, state, alpha:float, beta:float, depth:int):
        if game.is_terminal(state):
            return (game.utility(state, player), None)
        v = float('-inf')
        coup = None
        for act in game.actions(state):
            if depth==max_depth:
                v2 = game.utility(game.transition(state,act), player)
                #print(v2)
            else:
                v2, a2 = min_value(game, game.transition(state,act), alpha, beta, depth + 1)
            if v2>v:
                v,coup = v2 - 10000*depth, act
                alpha =max(alpha, v)
            if v>=beta:
                return (v,coup)
        #print("------MAX------")
        #print(state)
        #print("Coup choisi", coup)
        #print("Prochain état", game.transition(state,coup))
        return (v,coup)

    def min_value(game:Game, state, alpha:float, beta:float, depth:int):
        if game.is_terminal(state):
            return (game.utility(state, player), None)
        v = float('+inf')
        coup = None
        for act in game.actions(state):
            if depth==max_depth:
                v2 = game.utility(game.transition(state,act), player)
                #print(v2)
            else:
                v2, a2 = max_value(game, game.transition(state,act), alpha, beta,depth + 1)
            if v2<v:
                v,coup = v2 + 10000*depth, act
            beta = min(beta,v)
            if v<=alpha:
                return (v,coup)
        #print("------Min------")
        #print(state)
        #print("Coup choisi", coup)
        #print("Prochain état", game.transition(state,coup))
        return (v,coup)

    v, coup = max_value(game,state, float('-inf'), float('+inf'), 0)
    return coup