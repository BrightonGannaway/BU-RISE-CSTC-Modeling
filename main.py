from simulation import Simulation
import matplotlib.pyplot as plt 
from model import CSTC_Model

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

    for i, label in enumerate(labels):
        plt.plot(sol.t, sol.y[i], label=label)

    # plt.plot(sol.t, sol.y[i], label=label)

    plt.xlabel("Time")
    plt.ylabel("Activity")
    plt.legend()

    
    plt.show()

if __name__ == "__main__":
    main()