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
        for c in range(0,3):
             for r in range(0,6):
                  if (state[c+7*r]==state[c+7*r+1] and state[c+7*r]==state[c+7*r+2] and state[c+7*r]==state[c+7*r+3] and state[c+7*r]!=0 and state[c+7*r+1]!=0 and state[c+7*r+2]!=0 and state[c+7*r+3]!=0):
                    return True
        return False

    def utility(self, state, player):
          if self.to_move(state)!=player:
                return state.count(0)
          else: 
                return -state.count(0)
        