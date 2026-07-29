from simulation import Simulation
from perturbation import ParameterPerturbation


import matplotlib.pyplot as plt
import numpy as np
from model import CSTC_Model
from parameters import DEFAULT_PARAMETERS as DP
from parameters import connectivity_matrix


def main():

    # computing parameters
    defaults = DP
    sim = Simulation(CSTC_Model)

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
    # for i, label in enumerate(labels):
    #     plt.plot(sol.t, sol.y[i], label=label)


    ei = [
        [[8, 40], [15, 40], [20, 40], [30, 40]],
        [[8, 20], [15, 20], [20, 20], [30, 20]],
        [[8, 10], [15, 10], [20, 10], [30, 10]],
    ]


    # --- replicate figure 2 ----

    # fig, axs = plt.subplots(nrows=3, ncols=4)
    # for row in range(len(ei)):
    #     for col in range(len(ei[row])):
    #         DP["ce"] = ei[row][col][0]
    #         DP["ci"] = ei[row][col][1]
    #         sol = sim.run(y0=y0)

    #         ax = axs[row, col]
    #         ax.set_yscale('log')
    #         ax.set_yticks([0.001, 0.01, 0.1, 1.0])
    #         ax.set_ylim(0.001, 1.0)
    #         ax.plot(sol.t, sol.y[0], label="Cortex")
    #         ax.plot(sol.t, sol.y[1], label="Striatum")
    #         ax.plot(sol.t, sol.y[6], label="Thalamus")


    #sensitivity analysis
    e = [1.5, 1.2, 1.1, 1, 0.9, 0.8, 0.5]
    parameters = (ParameterPerturbation(changes={"ce": +0}, scale=e[3])).apply_global(defaults, 0)
    model = CSTC_Model(parameters)
    sim = Simulation(model)
    sol = sim.run_global(y0=y0)
    plt.plot(sol.t, sol.y[0], label="Cortex")
    plt.plot(sol.t, sol.y[1], label="Striatum")
    plt.plot(sol.t, sol.y[6], label="Thalamus")

    logged_states = []
    for state in sol.y:
        logged_states.append(state)

    np.array(logged_states).tofile("control.txt")


    #---- multi sensitivity analysis ----

    # fig, axs = plt.subplots(nrows=7, ncols=1)
    # for i in range(len(e)):
    #     parameters = (ParameterPerturbation(changes={"ce": +0}, scale=e[i])).apply_global(defaults, 0)
    #     model = CSTC_Model(parameters)
    #     sim = Simulation(model)
    #     sol = sim.run_global(y0=y0)
    #     ax = axs[i]
    #     ax.set_yscale('log')
    #     ax.set_yticks([0.001, 0.01, 0.1, 1.0])
    #     ax.set_ylim(0.001, 1.0)
    #     ax.plot(sol.t, sol.y[0], label="Cortex")
    #     ax.plot(sol.t, sol.y[1], label="Striatum")
    #     ax.plot(sol.t, sol.y[6], label="Thalamus")


    plt.xlabel("Model Time")
    plt.ylabel("Activity")
    plt.legend()

    plt.show()


if __name__ == "__main__":
    main()
