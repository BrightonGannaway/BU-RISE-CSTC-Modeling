import numpy as np

import math

from parameters import State
from parameters import SIGMOIDAL_PARAMETERS as DP
from parameters import DEFAULT_PARAMETERS as DP

class CSTC_Model:
    def __init__(self, parameters):
        self.p = parameters


    def derivatives(t, y):

            #ei is a string representing excitation ("e") or inhibition ("i")
        def sigmoid(Z, ei):
            S = (1/(1 + math.exp(
                -DP["b" + ei] * (Z - DP["theta_" + ei])
                ))
                - 1/(1 + math.exp(
                    DP["b" + ei] * DP["theta_" + ei]
                ))
            )

            return S
        
        C = y[State.C] #Cortex
        D1 = y[State.D1] #D1-MSNs
        D2 = y[State.D2] #D2-MSNs
        E = y[State.E] #GPe (external globus pallidus)
        S = y[State.S] #STN (subthalamic nucleus)
        I = y[State.I] #GPi (internal globus pallidus)
        T = y[State.T] #Thalamus

        '''The equation goes as follows: the decay of the region's
        activity plus the available saturation of the region times the 
        probability that the region will become more or less active based
        on the inputs of other regions
        '''
        
        dC = -C + (1 - C) * sigmoid(DP["ce"] * T, "e")
        d1 = -D1 + (1 - D1) * sigmoid(DP["ce"] * C + DP["ce"] * T - DP["ci"] * D2, "i")
        d2 = -D2 + (1 - D2) * sigmoid(DP["ce"] * C + DP["ce"] * T - DP["ci"] * D1, "i")
        dE = -E + (1 - E) * sigmoid(-DP["ci"] * D2,"i")
        dS = -S + (1 - S) * sigmoid(-DP["ci"] * E,"e")
        dI = -I + (1 - I) * sigmoid(-DP["ci"] * D1 + DP["ce"] * S, "i")
        dT = -T + (1 - T) * sigmoid(-DP["ci"] * I + DP["P"], "e") #p is stimulus inputted into thalamus

        return np.array([dC, d1, d2, dE, dS, dI, dT])

