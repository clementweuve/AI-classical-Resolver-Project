from classical_ai.problems.tictactoe import TicTacToe
from classical_ai.problems.connectfour import ConnectFour
from classical_ai.games.minimax import decision_minimax, decision_minimax_alphabeta, decision_minimax_depthmax

def test_tictactoe():
    start_state=[0,0,0,0,0,0,0,0,0]
    problem = TicTacToe(start_state)
    while problem.is_terminal(start_state)==False:
        coup=decision_minimax_alphabeta(problem, tuple(start_state))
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


def test_connectfour():

    start_state=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    problem = ConnectFour(start_state)
    while problem.is_terminal(start_state)==False:
        coup=decision_minimax_depthmax(problem, tuple(start_state), 5)
        print(coup)
        start_state=list(problem.transition(start_state,coup))
        print(start_state)
        print("Etat : ")
        print("_______")
        for i in range(0,6):
            for j in range(0,6):
                print(start_state[j+7*i], end=" ")
            print(start_state[6+7*i])
        print("‾‾‾‾‾‾‾")

        if problem.is_terminal(start_state):
            break

        n=-1
        while (n<0 or n>7 or not problem.is_valid_action(start_state, n)):
            print("Jouez :")
            n = int(input())
        start_state = list(problem.transition(tuple(start_state), n))

        print(start_state)
        print("Etat après user : ")
        print("_______")
        for i in range(0,6):
            for j in range(0,6):
                print( f"{start_state[j+7*i]}", end=" ")
            print(f"{start_state[6+7*i]}")
        print("‾‾‾‾‾‾‾")


    print("Etat final : ")
    print("_______")
    for i in range(0,6):
        for j in range(0,6):
            print(start_state[j+7*i], end=" ")
        print(start_state[6+7*i])
    print("‾‾‾‾‾‾‾")

#test_tictactoe()
test_connectfour()