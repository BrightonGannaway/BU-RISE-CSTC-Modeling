from simulation import Simulation
from perturbation import ParameterPerturbation
from simulation_result import Simulation_Result
from analyze_results import Graph_Analyzer
from analyze_results import Bifurcation_Analyzer


import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as colors


import numpy as np
from model import CSTC_Model
from parameters import DEFAULT_PARAMETERS as DP
from parameters import connectivity_matrix
from parameters import OCD_matrix
from parameters import State

from result_constants import *


def main():

    # computing parameters
    defaults = DP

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

    total_time = 100
    dt = 0.001
    iterations = round(total_time / dt)

    last_points = round(iterations * 0.1)

    # setup parameter range and state space
    ce_steps = 60
    r_values = np.linspace(0, 40, ce_steps)

    model = CSTC_Model(DP)
    sim = Simulation(model)


    activity_starts = np.linspace(-0.2, 0.6, 30)

    for i, start in enumerate(activity_starts):
        y0[State.C] = start
        y0[State.D1] = start
        y0[State.D2] = start


        # analyzer = Bifurcation_Analyzer(sim)
        # x, y = analyzer.sweep(
        #     parameter=["ce", "ce1"],
        #     values=r_values,
        #     y0=y0,
        #     variable=State.C
        # )

        local_analyzer = Bifurcation_Analyzer(sim)
        x1, y1 = local_analyzer.sweep(
            parameter="ce1",
            values=r_values,
            y0=y0,
            variable=State.C
        )

        print(f" ---- {round((i + 1)/len(activity_starts) * 100, 3)}% ---- Total")
        # plt.scatter(x, y, s=8, marker='o', color="red", label="untreated", alpha=0.8)
        plt.scatter(x1, y1, s=8, marker='^', color="blue", label="treated", alpha=0.8)
    plt.axline(xy1=(0, EQ_GLOBAL_E20_I20), slope=0, color="black", linestyle='--', lw=4, alpha=0.35)
    plt.title("Cortical Equilibrium Under Local Excitation Perturbation\nce = 15 | ci = 40")
    plt.xlabel("ce'")
    plt.ylabel("Cortex Activity")



    # -- END OF CODE SEGMENT --- #
    # plt.legend()
    plt.savefig("fig_5.svg", format="svg")
    plt.show()


if __name__ == "__main__":
    main()
