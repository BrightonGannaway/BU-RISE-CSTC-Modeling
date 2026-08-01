from abc import ABC, abstractmethod
from parameters import connectivity_matrix
import copy


class Perturbation(ABC):

    @abstractmethod
    def apply_global(self, parameters, t):
        pass

    def apply_local(self, connectivity_matrix, t):
        pass


class ParameterPerturbation(Perturbation):

    def __init__(self, changes=None, source=None, target=None, delta=0, scale=1):
        self.changes = changes
        self.source = source
        self.target = target
        self.delta = delta
        self.scale = scale

    def apply_global(self, parameters, t):
        p = parameters.copy()
        if self.changes is not None:
                for (
                    key,
                    delta,
                ) in self.changes.items():
                    p[key] = p[key] * self.scale + delta


        return p

    def apply_local(self, matrix, t):
        m = copy.deepcopy(matrix)
        if self.source is not None and self.target is not None:
            m[self.source][self.target] = m[self.source][self.target] * self.scale + self.delta

        elif self.source is not None:
            for key, value in m[self.source].items():
                m[self.source][key] = m[self.source][key] * self.scale + self.delta  

        elif self.target is not None: 
            for outer_key, inner_dict in m.items():
                if self.target in inner_dict:
                    inner_dict[self.target] = inner_dict[self.target] * self.scale + self.delta

        return m
