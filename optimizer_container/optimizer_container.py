from abc import ABC, abstractmethod
from enum import Enum

class VarType(Enum):
    CONTINUOUS = "continuous"
    INTEGER = "integer"

class OptimizerContainer(ABC):
    def __init__(self):
        self.vars = {}
        self.objective = None
        self.z_sol = {}
        
    @abstractmethod #Note: "self" is a parameter as the actual object of this class is passed to the called method
    def add_var(self,*, name, lb=0, ub=None, vtype=VarType.CONTINUOUS):
        pass

    @abstractmethod
    def add_constraint(self,*, expr, sense, rhs, name=None):
        pass

    @abstractmethod
    def add_objective_term(self, *,expr):
        pass
    
    @abstractmethod
    def set_objective(self):
        pass

    @abstractmethod
    def solve(self):
        pass

    @abstractmethod
    def get_value(self):
        pass

