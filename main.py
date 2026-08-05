from simulation import Simulation
from perturbation import ParameterPerturbation
from simulation_result import Simulation_Result
from analyze_results import Graph_Analyzer
from analyze_results import Bifurcation_Analyzer
from analyze_results import stability_analysis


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

    # -- END OF CODE SEGMENT --- #
    # plt.legend()
    plt.savefig("fig_9.svg", format="svg")
    plt.show()


if __name__ == "__main__":
    main()
