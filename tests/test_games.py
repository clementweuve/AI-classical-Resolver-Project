from classical_ai.problems.tictactoe import TicTacToe
from classical_ai.games.minimax import decision_minimax

def test_tictactoe():
    start_state=[0,0,0,0,0,0,0,0,0]
    problem = TicTacToe(start_state)
    while problem.is_terminal(start_state)==False:
        coup=decision_minimax(problem, tuple(start_state))
        print(coup)
        start_state=list(problem.transition(start_state,coup))

        print("Etat : ")
        print("_______")
        print(f"|{start_state[0]}|{start_state[1]}|{start_state[2]}|")
        print(f"|{start_state[3]}|{start_state[4]}|{start_state[5]}|")
        print(f"|{start_state[6]}|{start_state[7]}|{start_state[8]}|")
        print("‾‾‾‾‾‾‾")

        if problem.is_terminal(start_state):
            break

        n=-1
        while (n<0 or n>8 or not problem.is_valid_action(start_state, n)):
            print("Jouez :")
            n = int(input())
        start_state = list(problem.transition(tuple(start_state), n))


        print("Etat après user : ")
        print("_______")
        print(f"|{start_state[0]}|{start_state[1]}|{start_state[2]}|")
        print(f"|{start_state[3]}|{start_state[4]}|{start_state[5]}|")
        print(f"|{start_state[6]}|{start_state[7]}|{start_state[8]}|")
        print("‾‾‾‾‾‾‾")


    print("Etat final : ")
    print("_______")
    print(f"|{start_state[0]}|{start_state[1]}|{start_state[2]}|")
    print(f"|{start_state[3]}|{start_state[4]}|{start_state[5]}|")
    print(f"|{start_state[6]}|{start_state[7]}|{start_state[8]}|")
    print("‾‾‾‾‾‾‾")

test_tictactoe()