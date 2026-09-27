from classical_ai.core.search import Problem, Node
from collections import deque
from heapq import heappush, heappop

def bfs(pb:Problem) -> Node | None:
    start = Node(current_state=pb.init_state)
    if pb.goal_test(start.current_state):
        return start
    file = deque([start])
    reached = set()
    reached.add(start.current_state)
    while file:
        node = file.popleft()
        children = node.expansion(pb)
        for n in children:
            if n.current_state not in reached:
                reached.add(n.current_state)
                if pb.goal_test(n.current_state):
                    return n
                else:
                    file.append(n)
    return None

def dfs(pb:Problem) -> Node | None:
    start = Node(current_state=pb.init_state)
    if pb.goal_test(start.current_state):
        return start
    pile = deque([start])
    reached = set()
    reached.add(start.current_state)
    while pile:
        node = pile.pop()
        children = node.expansion(pb)
        for n in reversed(children):
            if n.current_state not in reached:
                reached.add(n.current_state)
                if pb.goal_test(n.current_state):
                    return n
                else:
                    pile.append(n)
    return None

def ids(pb:Problem, depth_limit:int=1) -> Node | None:
    start = Node(current_state=pb.init_state)
    if pb.goal_test(start.current_state):
        return start
    pile = deque([start])
    while pile:
        node = pile.pop()
        children = node.expansion(pb)
        for n in reversed(children):
            if not node.is_cycle(n.current_state) and n.depth<=depth_limit:
                if pb.goal_test(n.current_state):
                    return n
                else:
                    pile.append(n)
    return ids(pb, depth_limit+1)

def ucs(pb:Problem) -> Node | None:
    start = Node(current_state=pb.init_state)
    queue = []
    heappush(queue, start)
    reached = {start.current_state: start.acc_cost}
    nodes_expanded = 0
    while queue:
        nodes_expanded += 1
        node = heappop(queue)
        if pb.goal_test(node.current_state):
            print("UCS : ", nodes_expanded, " noeuds explores")
            return node
        children = node.expansion(pb)
        for n in (children):
            if n.current_state not in reached or n.acc_cost < reached[n.current_state]:
                reached[n.current_state] = n.acc_cost
                heappush(queue,  n)
    return None