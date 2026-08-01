from simulation import Simulation
from perturbation import ParameterPerturbation
from simulation_result import Simulation_Result
from analyze_results import Graph_Analysis


import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as colors


import numpy as np
from model import CSTC_Model
from parameters import DEFAULT_PARAMETERS as DP
from parameters import connectivity_matrix
from parameters import OCD_matrix


def main():

    # computing parameters
    defaults = DP
    p = ParameterPerturbation(changes={"ce":+20, "ci":-20}).apply_global(DP, 0)
    model = CSTC_Model(p)
    sim = Simulation(model)

    # initial conditions
    y0 = [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
    ]
    labels = ["Cortex", "D1", "D2", "GPe", "STN", "GPi", "Thalamus"]

    # --- CODESEGMENT --- PLEASE SAVE --- YES I KNOW THIS IS UNPROFESSIONAL --- #

    model = CSTC_Model(DP)
    sim = Simulation(model)
    sol = sim.run_global(y0=y0)

    plt.yscale('log')
    plt.yticks([0.001, 0.01, 0.1, 1.0])
    plt.ylim(0.001, 1.0)
    plt.plot(sol.t, sol.y[0], label="Cortex", color="red")
    plt.plot(sol.t, sol.y[1], label="Striatum", color="green")
    plt.plot(sol.t, sol.y[6], label="Thalamus", color="blue")
    plt.title("Evolution of CSTC temporal behavior\nce = 15 | ci = 40")

            
    # -- END OF CODE SEGMENT --- #

    # for i, label in enumerate(labels):
    #     plt.plot(sol.t, sol.y[i], label=label)

    # print(len(sol.t))

    # plt.xlabel("Model Time")
    # plt.ylabel("Activity")
    # plt.legend()
    plt.savefig("fig_1.svg", format="svg")
    plt.show()


if __name__ == "__main__":
    main()
