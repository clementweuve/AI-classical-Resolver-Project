from classical_ai.core.search import Problem, Node
from collections import deque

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
        
        