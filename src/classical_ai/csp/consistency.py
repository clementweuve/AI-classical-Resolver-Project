from classical_ai.core.csp import CSP

def AC3(csp:CSP)->bool:
    """
        AC3 algorithm to check arc consistency.

        Args:
            csp

        Returns:
            A boolean (true means that the csp is arc consistent)

    
    
    """

    def reviser(csp:CSP, xi:tuple, xj:tuple)->bool:
        modif = False
        for x in csp.get_domain(xi):
            possible = False
            for y in csp.get_domain(xj):
                if (csp.is_satisfied((x,y))):
                    possible = True
            if (possible==False):
                csp.remove_from_domain(xi,x)
                modif = True
        return modif


    file = csp.get_all_arcs()

    while (len(file)!=0):
        arc = file.pop()
        if reviser(csp,arc[0], arc[1]):
            if (len(csp.get_domain(arc[0]))==0):
                return False
            neighbors = csp.get_neighbors(arc[0])
            neighbors.remove(arc[1])
            for xk in neighbors:
                if (xk, arc[0]) not in file:
                    file.append((xk, arc[0]))
    return True
