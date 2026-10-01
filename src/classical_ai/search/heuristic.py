from classical_ai.core.search import Problem, Node
from heapq import heappush, heappop

def a_star(pb:Problem) -> Node | None:
    nodes_expanded = 0
    start = Node(current_state=pb.init_state)
    queue = []
    heappush(queue, (start.acc_cost + pb.heuristique(start.current_state),start))
    reached = {start.current_state: start.acc_cost +pb.heuristique(start.current_state)}
    while queue:
        nodes_expanded += 1
        node = heappop(queue)
        if pb.goal_test(node[1].current_state):
            print("A* : ", nodes_expanded, " noeuds explores")
            return node[1]
        children = node[1].expansion(pb)
        for n in (children):
            h = pb.heuristique(n.current_state)
            if n.current_state not in reached or n.acc_cost+h < reached[n.current_state]:
                reached[n.current_state] = n.acc_cost + h
                heappush(queue, (n.acc_cost + h, n))
    return None

def greedybfs(pb:Problem) -> Node | None:
    nodes_expanded = 0
    start = Node(current_state=pb.init_state)
    queue = []
    heappush(queue, (pb.heuristique(start.current_state),start))
    reached = {start.current_state}
    while queue:
        nodes_expanded += 1
        node = heappop(queue)
        if pb.goal_test(node[1].current_state):
            print("Greedy BFS : ", nodes_expanded, " noeuds explores")
            return node[1]
        children = node[1].expansion(pb)
        for n in (children):
            h = pb.heuristique(n.current_state)
            if n.current_state not in reached:
                reached.add(n.current_state)
                heappush(queue, (h, n))
    return None