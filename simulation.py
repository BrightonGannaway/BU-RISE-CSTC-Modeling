from scipy.integrate import solve_ivp
import numpy as np

class Simulation:

    def __init__(self, model):
        self.model = model

    def run(self, y0, t_span=(0, 100), dt=0.001):

        t_eval = np.arange(t_span[0], t_span[1], dt)
        solution = solve_ivp(
            self.model.derivatives,
            t_span,
            y0,
            t_eval=t_eval,
            method="RK45"
        )

        return solution




