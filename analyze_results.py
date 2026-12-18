import numpy as np
from scipy.signal import find_peaks
from scipy.optimize import curve_fit
import similaritymeasures as sm

import copy

class Graph_Analyzer:

    #cleanup methods
    def condense(self, x1, y1, x2, y2):
        experimental = np.column_stack((x2, y2))
        numerical = np.column_stack((x1, y1))
        return {"exp": experimental, "num":numerical}

    #behavior methods
    def is_osc_decay(self, x, y):
        #find peaks
        peak_indeces, _ = find_peaks(y)
        t_peaks = x[peak_indeces]
        y_peaks = y[peak_indeces]

        #define exp decay
        def envelope(x, a, lam):
            return a * np.exp(-lam * x)

        #find peak amplitudes
        popt, _ = curve_fit(envelope, t_peaks, y_peaks, p0=[1.0, 0.01]) 
        amp_decay_rate = popt[1]

        #thresh
        threshold = 0.001
        if amp_decay_rate > threshold:
            return True
        else:
            return False

    #fit methods
    def MSE(self, x1, y1, x2, y2):
        ''' Graph 1 = numerical result\n
        Graph 2 = experimental result 
        ''' 
        graphs = self.condense(x1, y1, x2, y2)
        score = sm.mse(graphs["exp"], graphs["num"])
        return score 
    
    def MAE(self, x1, y1, x2, y2):
        ''' Graph 1 = numerical result\n
        Graph 2 = experimental result 
        ''' 
        graphs = self.condense(x1, y1, x2, y2)
        score = sm.mae(graphs["exp"], graphs["num"])
        return score 

    def area(self, x1, y1, x2, y2):
        ''' Graph 1 = numerical result\n
        Graph 2 = experimental result 
        ''' 
        graphs = self.condense(x1, y1, x2, y2)
        score = sm.area_between_two_curves(graphs["exp"], graphs["num"])
        return score 

class Bifurcation_Analyzer:

    def __init__(self, simulator):
        self.sim = simulator
            




    def sweep(self, 
              parameter, 
              values, 
              y0 = [0, 0, 0, 0, 0 ,0 ,0],
              measurement="equilibrium",
              regions="",
              direction="forward",
              continuation=True,
              variable=0, 
              transient_fraction=0.8):

        x = []
        y = []

        current_y0 = np.array(y0, dtype=float)

        #original parameters
        original = copy.deepcopy(self.sim.model.p)

        for i, value in enumerate(values):
            #reset param to clean for new value
            self.sim.model.p = copy.deepcopy(original)

            if type(parameter) == list:
                for param in parameter:
                    self.sim.model.p[param] = value
            else:
                self.sim.model.p[parameter] = value

            result = self.sim.run_global(y0)

            signal = result.y[variable]

            start = int(len(signal) * transient_fraction)
            signal = signal[start:]

            if measurement == "equilibrium":
                activity = np.mean(signal)
                x.append(value)
                y.append(activity)

            elif measurement == "peaks":
                peaks, _ = find_peaks(signal)
                for peak in signal[peaks]:
                    x.append(value)
                    y.append(peak)

            else:
                raise ValueError("Unknown measurement")

            #continuation analyzing multiple equilibria 
            # current_y0 = result.y[:, -1].copy()
            print(f"{round((i + 1)/len(values) * 100, 3)}% done with sweep")

        self.sim.model.p = original
        return np.array(x), np.array(y)







        # x_parameters = []
        # y_bif = []

        # for r in values:
        #     self.model.p[parameter] = r

        #     sol = self.sim.run_global(y0=zeroes)
        #     tail = sol.y[:, -500:]
        #     signal = tail[variable]
        #     peaks, _ = find_peaks(signal)
        #     activities = signal[peaks]

        #     for a in activities:
        #         x_parameters.append(r)
        #         y_bif.append(a)

        # return (x_parameters, y_bif)

def stability_analysis(result, variable, transient_fraction=0.8, measurement="equilibrium"):
        signal = result.y[variable]

        start = int(len(signal) * transient_fraction)
        signal = signal[start:]

        if measurement == "equilibrium":
            activity = np.mean(signal)
            return activity

        if measurement == "peaks":
            peaks, _ = find_peaks(signal)
            return peaks