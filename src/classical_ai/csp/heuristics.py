from classical_ai.core.csp import CSP

def MRV(csp:CSP, affectation):
    domains = csp.get_all_domains()
    non_affectees = [x for x in domains if x not in affectation]
    l =  sorted(non_affectees, key=lambda k:len(domains[k]))
    return l[0]


def LCV(csp:CSP, var, affectation)->list:
    neighbors = [x for x in csp.get_neighbors(var) if x not in affectation]

    def count_conflicts(val):
        conflicts=0
        for n in neighbors:
            if val in csp.get_domain(n):
                conflicts+=1
        return conflicts

    return sorted(csp.get_domain(var), key=count_conflicts)