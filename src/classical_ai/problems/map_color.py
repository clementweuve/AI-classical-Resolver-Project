from classical_ai.core.csp import CSP

class Map_Color(CSP):

    def __init__(self, vars, domains, neighbors):
        super().__init__(vars,domains, neighbors)

    def is_satisfied(self, e:list)->bool:
        if (e[0] == e[1]):
            return False
        return True