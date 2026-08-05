import numpy as np

import math

import json

from parameters import State
from parameters import SIGMOIDAL_PARAMETERS as p
from parameters import DEFAULT_PARAMETERS as p
from parameters import connectivity_matrix


class CSTC_Model:
    def __init__(self, parameters):
        self.p = parameters
        self.perturbations = []
        self.matrix = connectivity_matrix

            # ei is a string representing excitation ("e") or inhibition ("i")
    def sigmoid(self, Z, ei):
        S = 1 / (1 + math.exp(-p["b" + ei] * (Z - p["theta_" + ei]))) - 1 / (
            1 + math.exp(p["b" + ei] * p["theta_" + ei])
        )

        return S

    def derivatives(self, t, y):

        p = self.p

        C = y[State.C]  # Cortex
        D1 = y[State.D1]  # D1-MSNs
        D2 = y[State.D2]  # D2-MSNs
        E = y[State.E]  # GPe (external globus pallidus)
        S = y[State.S]  # STN (subthalamic nucleus)
        I = y[State.I]  # GPi (internal globus pallidus)
        T = y[State.T]  # Thalamus

        """The equation goes as follows: the decay of the region's
        activity plus the available saturation of the region times the 
        probability that the region will become more or less active based
        on the inputs of other regions
        """

        dC = -C + (1 - C) * self.sigmoid(p["ce1"] * T, "e")
        d1 = -D1 + (1 - D1) * self.sigmoid(p["ce1"] * C + p["ce1"] * T - p["ci"] * D2, "i")
        d2 = -D2 + (1 - D2) * self.sigmoid(p["ce1"] * C + p["ce1"] * T - p["ci"] * D1, "i")
        dE = -E + (1 - E) * self.sigmoid(-p["ci1"] * D2, "i")
        dS = -S + (1 - S) * self.sigmoid(-p["ci"] * E, "e")
        dI = -I + (1 - I) * self.sigmoid(-p["ci1"] * D1 + p["ce"] * S, "i")
        dT = -T + (1 - T) * self.sigmoid(-p["ci1"] * I + p["P"], "e")  # p is stimulus inputted into thalamus

        return np.array([dC, d1, d2, dE, dS, dI, dT])

    def derivatives_local(self, t, y):
        sigmoid = self.sigmoid
        p = self.p
        m = self.matrix

        C = y[State.C]  # Cortex
        D1 = y[State.D1]  # D1-MSNs
        D2 = y[State.D2]  # D2-MSNs
        E = y[State.E]  # GPe (external globus pallidus)
        S = y[State.S]  # STN (subthalamic nucleus)
        I = y[State.I]  # GPi (internal globus pallidus)
        T = y[State.T]  # Thalamus

        dC = -C + (1 - C) * self.sigmoid(m["T"]["C"] * T, "e")
        d1 = -D1 + (1 - D1) * self.sigmoid(m["C"]["D1"] * C + m["T"]["D1"] * T - m["D2"]["D1"] * D2, "i")
        d2 = -D2 + (1 - D2) * self.sigmoid(m["C"]["D2"] * C + m["T"]["D2"] * T - m["D1"]["D2"] * D1, "i")
        dE = -E + (1 - E) * self.sigmoid(-m["D2"]["E"] * D2, "i")
        dS = -S + (1 - S) * self.sigmoid(-m["E"]["S"] * E, "e")
        dI = -I + (1 - I) * self.sigmoid(-m["D1"]["I"] * D1 + m["S"]["I"] * S, "i")
        dT = -T + (1 - T) * self.sigmoid(-m["I"]["T"] * I + p["P"], "e")  # p is stimulus inputted into thalamus



        return np.array([dC, d1, d2, dE, dS, dI, dT])