from abc import ABC, abstractmethod

class CSP(ABC):
    def __init__(self, vars, domains, neighbors):
        self.vars = vars
        self.domains = domains
        self.neighbors=neighbors


    @abstractmethod
    def is_satisfied(self, e)->bool:
        pass

    def get_vars(self)->list:
        return self.vars

    def get_neighbors(self, key)->list:
        return self.neighbors[key]

    def get_all_neighbors(self)->dict:
        return self.neighbors

    def remove_from_domain(self, key, v)->None:
        self.domains[key].remove(v)


    def get_domain(self, key)->dict:
        return self.domains[key]

    def get_all_domains(self)->dict:
        return self.domains

    def get_all_arcs(self)->list:
        """
        retourne la liste des arcs sous forme de couples (set aussi car l'ordre dans les couples ne compte pas) <- temporaire A MODIF FIN PROJET
        """
        s = list()
        for v in self.vars:
            for n in self.neighbors[v]:
                if ((v,n) not in s):
                    s.append((v,n))
        return s