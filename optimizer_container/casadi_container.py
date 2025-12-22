import casadi as ca
from optimizer_container import OptimizerContainer,VarType

class CasadiContainer(OptimizerContainer):

    def __init__(self):
        super().__init__()
        self.model = ca.Opti()
        
        self.g =[]
        self.lbg = []
        self.ubg = []
        self.discrete_flag = []
        
        
    def add_var(self,*, recipe, lb=0, ub=ca.inf, num_var=1,vtype=VarType.CONTINUOUS):
        
        if vtype == VarType.INTEGER:
            self.discrete_flag.append(True * num_var)
        elif vtype == VarType.CONTINUOUS:
            self.discrete_flag.append(False * num_var)
        else:
            raise ValueError("Unsupported variable type")
        
        z_vars = ca.MX.sym(f"z_{recipe}", num_var)
        
        
        for i in range(num_var):
            self.g.append(z_vars[i])
            self.lbg.append(lb)      # >= 0
            self.ubg.append(ub) # no upper bound
        
        self.vars[recipe] = z_vars
    

    def add_constraint(self, *, expr, lb=None, ub=None):
        
        if lb is None and ub is None:
            raise ValueError("add_constraint requires at least one of lb or ub")
        
        if lb is not None and ub is not None:
            
            self.g.append(expr)
            self.lbg.append(lb)
            self.ubg.append(ub)
            
        else:

            if lb is not None:
                self.g.append(expr)
                self.lbg.append(lb)
                self.ubg.append(ca.inf)
                
            if ub is not None:
                self.g.append(expr)
                self.lbg.append(-ca.inf)
                self.ubg.append(ub)
                
    def add_objective_term(self,*, expr):
        
            self.objective += expr
            
    def set_objective(self):
        pass #objective for casadi is set in solve method
    
    def solve(self):
        
        z_tot = []
        z_map_idx = {}
        offset = 0
        
        for recipe, z in self.vars.items():
            n = z.numel()
            z_tot.append(z)
            z_map_idx[recipe] = (offset, offset + n)
            offset += n
            
        X = ca.vertcat(*z_tot)
        
        nlp = {
            "x": X,
            "f": self.objective,
            "g": ca.vertcat(*self.g)
            }
        
        solver = ca.nlpsol("solver", "bonmin",nlp, {"discrete": self.discrete_flag})
        
        solution = solver(
            x0 = [0]*X.numel(),   # initial guess
            lbg=self.lbg,
            ubg=self.ubg
            )
        
        sol = solution["x"] 
        
        for recipe, (i0, i1) in z_map_idx.items():
            self.z_sol[recipe] = sol[i0:i1]
            

    def get_value(self):
        
        print(self.z_sol)
