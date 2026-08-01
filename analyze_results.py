import numpy as np
from scipy.signal import find_peaks
from scipy.optimize import curve_fit
import similaritymeasures as sm

class Graph_Analysis:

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
