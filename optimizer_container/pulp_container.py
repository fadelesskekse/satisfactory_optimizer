import pulp

from optimizer_container import OptimizerContainer, VarType

class PulpContainer(OptimizerContainer):
    
    def __init__(self):
        super().__init__()
        self.model = pulp.LpProblem("pulp_problem", pulp.LpMinimize)
        

    def add_var(self,*, recipe, lb=0, ub=None, num_var=1,vtype):
        if vtype == VarType.CONTINUOUS:
            pulp_type = "Continuous"
        elif vtype == VarType.INTEGER:
            pulp_type = "Integer"
        else:
            raise ValueError("Unsupported variable type")
        
        z_vars = [
            pulp.LpVariable(f"z_{recipe}_{i}", lowBound=lb, upBound=ub, cat=pulp_type) 
            for i in range(num_var)
        ]
        
        self.vars[recipe] = z_vars #This will keep track of what z_vars belong to what recipe

    def add_constraint(self,*, expr, lb=None,ub=None):
        if lb is None and ub is None:
         raise ValueError("add_constraint requires at least one of lb or ub")
        
        if lb is not None:
            constraint = (expr >= lb)
            self.model += constraint
            
        if ub is not None:
            constraint = (expr >= ub)
            self.model += constraint

    def add_objective_term(self,*, expr):
        
        self.objective += expr

    def set_objective(self):

        self.model += self.objective

    def solve(self):
        
        self.model.solve()
        
        status = pulp.LpStatus[self.model.status]
        # Throw error unless exactly Optimal
        if status != "Optimal":
            raise RuntimeError(f"Solver failed: status = {status}")
        
        for recipe, z_vars in self.vars.items():
            self.z_sol[recipe] = [
                pulp.value(z) for z in z_vars
            ]
        

    def get_value(self):
        
        if self.solution is None:
            raise RuntimeError("Model has not been solved yet")
        
        
        print(self.z_sol)