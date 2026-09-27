from classical_ai.core.search import Problem, Node


class Taquins_Pb(Problem):
    def __init__(self, init_state:tuple[int, ...]): #init_state de la forme [1,2,3,4,5,6,7,8,0] ou 0 represente le trou
        super().__init__(init_state)

    def actions(self, state:tuple[int, ...]):
        id = state.index(0)
        result = []
        if (id>=3) :
            result.append("UP") #action qui permet de monter le 0
        if (id<=5):
            result.append("DOWN") #action qui permet de descendre le 0
        if (id%3!=0):
            result.append("LEFT") #action qui permet de deplacer vers la gauche le 0 
        if (id%3!=2):
            result.append("RIGHT") #action qui permet de deplacer vers la droite le 0
        return result

    def transition(self, state:tuple[int, ...], action):
        id = state.index(0)
        temp = list(state)
        match action:
            case "UP":
                temp[id]=temp[id-3] #swap entre 0 et le chiffre du dessus
                temp[id-3]=0
            case "DOWN":
                temp[id]=temp[id+3] #swap entre 0 et le chiffre en dessous
                temp[id+3]=0
            case "LEFT":
                temp[id]=temp[id-1] #swap entre 0 et le chiffre a gauche
                temp[id-1]=0
            case "RIGHT":
                temp[id]=temp[id+1] #swap entre 0 et le chiffre a droite
                temp[id+1]=0
        return tuple(temp)
            

    def goal_test(self, state:tuple[int, ...]) -> bool:
        return state==(1,2,3,4,5,6,7,8,0)

    def action_cost(self, first_state, action, arrived_state):
        return super().action_cost(first_state, action, arrived_state)

    def heuristique(self, state):
        """
        Heuristique simple du jeu des taquins. On compte le nombre de taquins mal placés.
        Remarque : la distance de Manhattan de chaque taquin par rapport à son placement cible domine notre heuristique (AIMA chapitre 3)
        """
        h = 0
        for i in range(0,9):
            if state[i]!=0 and state[i] != i+1 :
                h+=1
        return h
