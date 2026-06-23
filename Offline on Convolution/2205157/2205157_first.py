import numpy as np
import matplotlib.pyplot as plt

class Signal:
    def __init__(self, INF):
        self.INF = INF
        self.signal = np.zeros(2*INF + 1, dtype=float)
        self.times = np.arange(-INF, INF+1)
    def set_value_at_time(self, t, value):
        if -self.INF <= t <= self.INF:
            self.signal[self.INF + t] = value
        else:
            print(f"Invalid time, should be within [{-self.INF}, {self.INF}]")
    def get_value_at_time(self, t):
        if -self.INF <= t <= self.INF:
            return self.signal[self.INF + t]
        return 0

    #shifted__ but non zero clipped values are safe 
    def shift(self, k):
        y = Signal(self.INF + np.abs(k))
        for t in range(-self.INF, self.INF+1):
            new_t = t + k
            y.signal[y.INF + new_t] = self.signal[self.INF + t]
        return y

    def add(self, other):
        y = Signal(self.INF)
        y.signal = self.signal + other.signal
        return y

    def multiply(self, scalar):
        y = Signal(self.INF)
        y.signal = scalar * self.signal
        return y

    def plot(self, title="Signal"):
        plt.stem(self.times, self.signal)
        plt.title(title)
        plt.xlabel("n")
        plt.ylabel("x[n]")
        plt.grid(True,alpha=0.4)
        plt.show()




class LTISystem:
    def __init__(self, impulse_response: Signal):
        self.h = impulse_response

    # impulse basically unit impulse signal, for each non zero position of main signal, coefficient is basically values of main signal at those positions
    def linear_combination_of_impulses(self, x: Signal):
        impulses = []
        coefficients = []

        for n in range(-x.INF, x.INF+1):
            coeff = x.get_value_at_time(n)
            if coeff != 0:
                delta = Signal(x.INF)
                delta.set_value_at_time(n, 1)
                impulses.append(delta)
                coefficients.append(coeff)
        return impulses, coefficients
        
    def output(self, x: Signal):
        new_INF = x.INF + self.h.INF

        y = Signal(new_INF)
        impulses, coefficients = self.linear_combination_of_impulses(x)
        # for impulse in impulses:
        #     impulse.plot()
        print(f"coefficients: {coefficients}")
        for i in range(len(impulses)):
            delta = impulses[i]
            c = coefficients[i]
            impulse_index = None
            for t in range(-delta.INF, delta.INF + 1):
                if delta.get_value_at_time(t) == 1:
                    impulse_index = t
                    break
            shifted_h = Signal(new_INF)
            for t in range(-self.h.INF, self.h.INF + 1):
                new_t = t + impulse_index
                shifted_h.set_value_at_time(new_t, self.h.get_value_at_time(t))
            shifted_h.plot()
            y = y.add(shifted_h.multiply(c))
        return y
