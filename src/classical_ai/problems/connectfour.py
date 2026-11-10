from classical_ai.core.games import Game

class ConnectFour(Game):
    def __init__(self, init_state:tuple[int, ...]): #init_state de la forme [X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,X,] ou X vaut 0 (case non prise), 1 (croix), 2 (rond)
            super().__init__(init_state)
            if init_state.count(1)<init_state.count(2):
                   print("Error : there must be more (or equal) 1 than 2")

    def to_move(self, state:tuple[int, ...]):
        if (state.count(2)<state.count(1)):
             return 2
        elif (state.count(1)>=state.count(2)):
                     return 1

    def actions(self, state:tuple[int, ...]):
        actions = []
        for c in range (0,7):
            if state[c]==0:
                actions.append(c)
        return actions

    def transition(self, state:tuple[int, ...], action):
        temp = list(state)
        for r in reversed(range(0,6)):
            if temp[action+7*r]==0:
                temp[action+7*r]=self.to_move(state)
                break
        return tuple(temp)

    def is_terminal(self, state:tuple[int, ...]):
        zero_found = False
        for i in state:
              if i==0:
                    #print("END : no more zero")
                    zero_found=True
        if zero_found==False:
            return True
        
        for r in range(6):
            for c in range(7 - 3):
                fenetre = [state[r*7+c+i] for i in range(4)]
                if (fenetre.count(1)==4 or fenetre.count(2)==4):
                    return True
                
        
        for c in range(7):
            for r in range(6 - 3):
                fenetre = [state[(r+i)*7+c] for i in range(4)]
                if (fenetre.count(1)==4 or fenetre.count(2)==4):
                    return True
        
        for r in range(6 - 3):
            for c in range(7 - 3):
                fenetre = [state[(r+i)*7+(c+i)] for i in range(4)]
                if (fenetre.count(1)==4 or fenetre.count(2)==4):
                    return True
                
        
        # 5. Somme sur les diagonales descendantes
        for r in range(3, 6):
            for c in range(7 - 3):
                fenetre = [state[(r-i)*7+(c+i)] for i in range(4)]
                if (fenetre.count(1)==4 or fenetre.count(2)==4):
                    return True
        return False
                

    @staticmethod
    def evaluer_quad(l, piece_max:int, piece_min:int):
        score = 0
        nb_max = l.count(piece_max)
        nb_min = l.count(piece_min)
        nb_vide = l.count(0)
        if nb_max > 0 and nb_min > 0:
            return 0

        if nb_max == 4:
            score += 1000000
        elif nb_max == 3 and nb_vide == 1:
            score += 10000
        elif nb_max == 2 and nb_vide == 2:
            score += 5

        if nb_min == 4:
            score -= 1000000
        elif nb_min == 3 and nb_vide == 1:
            score -= 10000
        elif nb_min == 2 and nb_vide == 2:
            score -= 5

        return score


    def utility(self, state, player):
        if player ==1:
            piece_max = 1
            piece_min = 2
        else:
            piece_max = 2
            piece_min = 1

        score_total = 0

        # 2. Somme sur toutes les fenêtres horizontales
        for r in range(6):
            for c in range(7 - 3):
                fenetre = [state[r*7+c+i] for i in range(4)]
                score_total += self.evaluer_quad(fenetre, piece_max, piece_min)

        # 3. Somme sur toutes les fenêtres verticales
        for c in range(7):
            for r in range(6 - 3):
                fenetre = [state[(r+i)*7+c] for i in range(4)]
                score_total += self.evaluer_quad(fenetre, piece_max, piece_min)

        # 4. Somme sur les diagonales montantes
        for r in range(6 - 3):
            for c in range(7 - 3):
                fenetre = [state[(r+i)*7+(c+i)] for i in range(4)]
                score_total += self.evaluer_quad(fenetre, piece_max, piece_min)

        # 5. Somme sur les diagonales descendantes
        for r in range(3, 6):
            for c in range(7 - 3):
                fenetre = [state[(r-i)*7+(c+i)] for i in range(4)]
                score_total += self.evaluer_quad(fenetre, piece_max, piece_min)

        return score_total            
        