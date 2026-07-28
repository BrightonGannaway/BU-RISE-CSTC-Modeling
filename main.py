from simulation import Simulation
import matplotlib.pyplot as plt 
from model import CSTC_Model
from parameters import DEFAULT_PARAMETERS as DP

def main():
    sim = Simulation(CSTC_Model)

    #initial conditions
    y0 = [
    0.0,
    0.0,
    0.0,
    0.0,
    0.0,
    0.0,
    0.0,
    ]

    sol = sim.run(y0=y0)

    labels = [
        "Cortex",
        "D1",
        "D2",
        "GPe",
        "STN",
        "GPi",
        "Thalamus"
    ]

    ei = [[[8, 40],[15, 40],[20, 40],[30, 40]],
          [[8, 20],[15, 20],[20, 20],[30, 20]],
          [[8, 10],[15, 10],[20, 10],[30, 10]]]

    # for i, label in enumerate(labels):
    #     plt.plot(sol.t, sol.y[i], label=label)

    fig, axs = plt.subplots(nrows=3, ncols=4)
    for row in range(len(ei)):
        for col in range(len(ei[row])):
            DP["ce"] = ei[row][col][0]
            DP["ci"] = ei[row][col][1]
            sol = sim.run(y0=y0)

            ax = axs[row, col]
            ax.set_yscale('log')
            ax.set_yticks([0.001, 0.01, 0.1, 1.0])
            ax.set_ylim(0.001, 1.0)
            ax.plot(sol.t, sol.y[0], label="Cortex")
            ax.plot(sol.t, sol.y[1], label="Striatum")
            ax.plot(sol.t, sol.y[6], label="Thalamus")

    plt.xlabel("Time (s)")
    plt.ylabel("Activity")
    plt.legend()

    
    plt.show()

if __name__ == "__main__":
    main()