from abc import ABC, abstractmethod

class CSP(ABC):
    def __init__(self, vars, domains, neighbors):
        self.vars = vars
        self.domains = domains
        self.neighbors=neighbors


    @abstractmethod
    def is_satisfied(self, e)->bool:
        """
            Check if the problem conditions are satisfied.

            Args: 
                e : takes all elements of the problem that could provide an answer regarding the validity of the conditions.
            
            Returns:
                A boolean (true means that all conditions are satisfied)
        
        
        """
        pass

    def get_vars(self)->list:
        """
            Returns CSP vars.
        
        """
        return self.vars

    def get_neighbors(self, key)->list:
        """
            Returns the neighbors of a CSP element.

            Args:
                key : the element whose neighbors we want.

            Returns:
                A list of neighbors.
        
        """
        return self.neighbors[key]

    def get_all_neighbors(self)->dict:
        """
        Returns neighbors of all elements.
        
        """
        return self.neighbors

    def remove_from_domain(self, key, v)->None:
        """
        Remove a value from a domain of an element.

        Args:
            key : the element from which we want to remove an element from the domain.
            v : value that we want to remove.
        """
        self.domains[key].remove(v)


    def get_domain(self, key)->list:
        """
            Returns the domain of a element.

            Args: 
                key : the element from which we want the domain.

            Returns :
                a list of possible values for the key.
        """
        return self.domains[key]

    def get_all_domains(self)->dict:
        """
        Returns domains of all elements
        """
        return self.domains

    def get_all_arcs(self)->list:
        """
            Returns the list of arcs as pairs (sets).
        """
        s = list()
        for v in self.vars:
            for n in self.neighbors[v]:
                if ((v,n) not in s):
                    s.append((v,n))
        return s