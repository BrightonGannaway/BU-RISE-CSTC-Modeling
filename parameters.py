DEFAULT_PARAMETERS = {
    "ce": 30,
    "ci": 30,
    "ce1": 20,
    "ce2": 20,
    "ci1": 20,
    "ci2": 20,
    "theta_e": 4,
    "be": 1.2,
    "theta_i": 2,
    "bi": 1,
    "P": 1,
    "tau_e": 4,
    "tau_i": 2,
}

SIGMOIDAL_PARAMETERS = {"theta_e": 4, "be": 1.2, "theta_i": 2, "bi": 1}

EXTERNAL_PARAMETERS = {"P": 1, "tau_e": 4, "tau_i": 2}


# Models the state activity of each region as a number between
# 0 (no activity) and 1 (completely active)
class State:

    C = 0
    D1 = 1
    D2 = 2
    E = 3
    S = 4
    I = 5
    T = 6


ce = DEFAULT_PARAMETERS["ce"]
ci = DEFAULT_PARAMETERS["ci"]

connectivity_matrix = {
    "C": {"D1": ce, "D2": ce},
    "D1":{"D2": ci, "I": ci},
    "D2":{"D1": ci, "E": ci},
    "E":{"S": ci},
    "S":{"I": ce},
    "I":{"T": ci},
    "T":{"C": ce, "D1": ce, "D2": ce}
}