from classical_ai.core.games import Game

class TicTacToe(Game):
    def __init__(self, init_state:tuple[int, ...]): #init_state de la forme [X,X,X,X,X,X,X,X,X] ou X vaut 0 (case non prise), 1 (croix), 2 (rond)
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
        for i in range(0, len(state)):
              if state[i]==0:
                    actions.append(i)
        return actions

    def transition(self, state:tuple[int, ...], action):
        temp = list(state)
        temp[action]=self.to_move(state)
        return tuple(temp)

    def is_terminal(self, state:tuple[int, ...]):
        zero_found = False
        for i in state:
              if i==0:
                    #print("END : no more zero")
                    zero_found=True
        if zero_found==False:
            return True
        if (state[0]==state[4] and state[0]==state[8] and state[0]!=0 and state[4]!=0 and state[8]!=0):
            return True
        elif (state[2]==state[4] and state[2]==state[6] and state[2]!=0 and state[4]!=0 and state[6]!=0):
              return True
        else:
            for i in range(0,3):
                  if (state[i]==state[i+3] and state[i]==state[i+6] and state[i]!=0 and state[i+3]!=0 and state[i+6]!=0):
                        return True
                  elif (state[i*3]==state[i*3+1] and state[i*3]==state[i*3+2] and state[i*3]!=0 and state[i*3+1]!=0 and state[i*3+2]!=0):
                        return True
        return False

    def utility(self, state, player)->int:
          if self.to_move(state)!=player:
                return state.count(0)
          else: 
                return -state.count(0)
        
    