from classical_ai.core.csp import CSP
from classical_ai.csp.heuristics import MRV, LCV

def backtracking_exploration(csp)->dict|None:
    """
    Backtracking algorithm to solve a CSP-type problem.

    Args :
        csp

    Returns:
        If a solution is found: a dictionary describing the solution
        If no solution is found: None
    
    """

    def backtrack(csp:CSP, affectation)->dict|None:
        complete = True
        for var in csp.get_vars():
            if (affectation.get(var)==None):
                complete = False
                break
        if (complete==True):
            return affectation

        var = MRV(csp, affectation)
        for val in LCV(csp, var, affectation):
            coherente = True
            for n in csp.get_neighbors(var):
                if n in affectation:
                    if (not csp.is_satisfied((affectation[n], val))):
                        coherente = False
                        break
            if (coherente==True):
                new_affectation = affectation.copy()
                new_affectation[var]=val
                result = backtrack(csp, new_affectation)
                if (result!=None):
                    return result
        return None 
                

    return backtrack(csp,{})