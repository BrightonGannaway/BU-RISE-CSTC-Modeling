from dataclasses import dataclass
import numpy as np

@dataclass
class Simulation_Result:
    parameters: dict
    perturbation: str
    t: np.ndarray
    y: np.ndarray


