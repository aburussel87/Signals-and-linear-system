import numpy as np
import matplotlib.pyplot as plt
from types import SimpleNamespace

class SmartIrrigation:
    def __init__(self, a=0.5, b=1.0, t_max=20, dt=0.01):
        self.vars = SimpleNamespace (
            a = a,
            b = b,
            t = np.arange(0,t_max,dt),
            dt = dt
        )

    def u_step(self):
        return np.ones_like(self.vars.t)
    def u_ramp(self):
        return 0.1 * self.vars.t
    def u_sin(self):
        return np.sin(0.5 * self.vars.t)
    def u_exponential(self): 
        return (1- np.exp(-0.3 * self.vars.t))
    def u_pulse(self):
        temp = np.ones_like(self.vars.t)
        temp[self.vars.t >=5] = 0
        return temp
    
    def my_trapz(self,y,x=None,dx =1.0):
        n = len(y)
        area = 0.0
        if x is None:
            for i in range(n-1):
                area += (y[i] + y[i+1])/2 * dx
        else:
            for i in range(n-1):
                dx_i = x[i+1] - x[i]
                area += (y[i]+y[i+1])/2 * dx_i
        return area
    

    def laplace_transform(self, f, s):
        integrand = f * np.exp(-1 * s * self.vars.t)
        F_of_s = self.my_trapz(integrand,self.vars.t)
        return F_of_s


    def inverse_laplace(self, s_list, F_s_values):
        t = self.vars.t
        N = len(s_list)
        delta_omega = (s_list[-1].imag - s_list[0].imag) / (N-1)
        h_reconstructed = np.zeros_like(t, dtype=float)

        for i, t_val in enumerate(t):
            sum_integral = 0.0 + 0.0j
            for k in range(N):
                s_k = s_list[k]
                weight = 0.5 if (k == 0 or k == N - 1) else 1.0
                sum_integral += weight * F_s_values[k] * np.exp(s_k * t_val)
            h_reconstructed[i] = (delta_omega / (2 * np.pi)) * sum_integral.real
        return h_reconstructed

    def H_s(self, s, U_s):
        return (self.vars.b/(self.vars.a + s)) * U_s
    
    def steady_state(self, h):
        """Mean of last 5% of signal."""
        return np.mean(h[int(0.95*len(h)):])

    def time_constant(self, h):
        """Time to first reach 63.2% of steady-state."""
        h_ss = self.steady_state(h)
        if h_ss == 0:
            return np.inf
        threshold = 0.632 * h_ss
        idx = np.where(h >= threshold)[0]
        if len(idx) > 0:
            return self.vars.t[idx[0]]
        return np.inf

    def rise_time(self, h):
        """Time to go from 10% to 90% of steady-state."""
        ss = self.steady_state(h)
    
        if ss == 0:
            return float('inf')
        t_10 = None
        t_90 = None
        
        t = self.vars.t   

        for i in range(len(h)):
            
            # check 10% condition
            if t_10 is None and h[i] >= 0.1 * ss:
                t_10 = t[i]           
            # check 90% condition
            if t_90 is None and h[i] >= 0.9 * ss:
                t_90 = t[i]

            if t_10 is not None and t_90 is not None:
                break
        
        if t_10 is not None and t_90 is not None:
            return t_90 - t_10
        else:
            return np.inf

    def settling_time(self, h):
        """Time after which h(t) stays permanently within ±2% of h_ss."""
        h_ss = self.steady_state(h)
        if h_ss == 0:
            return np.inf
        bound = 0.02 * h_ss
        lower_bound = h_ss - bound
        upper_bound = h_ss + bound

        outside = np.where((h < lower_bound) | (h > upper_bound))[0]
        if len(outside) > 0:
            return self.vars.t[outside[-1] + 1] if outside[-1] + 1 < len(self.vars.t) else np.inf
        return self.vars.t[0]

    def overshoot(self, h):
        """Percentage overshoot: (h_max - h_ss) / h_ss * 100."""
        h_ss = self.steady_state(h)
        if h_ss == 0:
            return 0
        h_max = np.max(h)
        return max(0.0, ((h_max-h_ss)/h_ss) * 100)


    def compute_metrics(self, h):
       
        return {
            "steady_state":  self.steady_state(h),
            "time_constant": self.time_constant(h),
            "rise_time":     self.rise_time(h),
            "settling_time": self.settling_time(h),
            "overshoot_%":   self.overshoot(h),
        }

    def euler_simulate(self, u):
        """
        Euler method for dh/dt = -a*h(t) + b*u(t)
        h[n+1] = h[n] + dt * (-a*h[n] + b*u[n])
        """
        h = np.zeros_like(self.vars.t)
        for n in range(len(self.vars.t) - 1):
            dhdt = -self.vars.a * h[n] + self.vars.b * u[n]
            h[n + 1] = h[n] + self.vars.dt * dhdt
        return h
    def u_error(self,u):
        e = -0.02 * self.vars.t + 0.08 * np.sin(8 * self.vars.t)
        u_corrupted = u + e
        return u_corrupted
    def ISE(self,h):
        h_ss = self.steady_state(h)
        integrand = (h_ss - h)**2
        ise = self.my_trapz(integrand,self.vars.t)
        return ise
    def RE(self,h):
        integrand = h**2
        result = self.my_trapz(integrand, self.vars.t)
        return result

##Change values of a, b to experiment with different system dynamics
def simulate_configuration(configs):
    Metrics = []
    for config in configs:
        system = SmartIrrigation(config[0], config[1], t_max=20, dt=0.01)

        inputs = {
            "Step Input":       ( system.u_step(),system.u_error(system.u_step())),
            "Exponential Input": (system.u_exponential(),system.u_error(system.u_exponential())),
        }
    
        # Bromwich contour parameters, set these values
        c = 0.1
        W = 120
        N = 2048
        s_list = c + 1j * np.linspace(-W, W, N)

        colors = ['#2196F3', '#4CAF50', '#FF5722', '#9C27B0', '#FF9800']

        for idx, (name, u) in enumerate(inputs.items()):
            print(f"Processing: {name}...")

            # --- Laplace --- set these values
            U_s_vals = [system.laplace_transform(u[0], s) for s in s_list]
            H_s_vals = [system.H_s(s, U_s) for s, U_s in zip(s_list, U_s_vals)]
            h_laplace = system.inverse_laplace(s_list, H_s_vals)
            print(f"\n  ► {name}")
            metrics = system.compute_metrics(h_laplace)
            Metrics.append(metrics)
            for k, v in metrics.items():
                print(f"      {k.replace('_',' ').title():<22}: {v}")

            # Corrupted
            c_U_s_vals = [system.laplace_transform(u[1], s) for s in s_list]
            c_H_s_vals = [system.H_s(s,U_s) for s, U_s in zip(s_list, c_U_s_vals)]
            c_h_laplace = system.inverse_laplace(s_list, c_H_s_vals)
            print(f"\n  ►Corrupted {name}")
            corrupted_metrics = system.compute_metrics(c_h_laplace)
            Metrics.append(corrupted_metrics)
            for k, v in corrupted_metrics.items():
                print(f"      {k.replace('_',' ').title():<22}: {v}")

            # --- Plot ---
            fig, axes = plt.subplots(1, 2, figsize=(14, 5), sharey=False)
            fig.suptitle(f"Smart Irrigation — {name}", fontsize=13, fontweight='bold')

            # Laplace subplot
            axes[0].plot(system.vars.t, u[0], 'b--', lw=1.8, label="Input u(t)")
            axes[0].plot(system.vars.t, h_laplace, color=colors[idx], lw=2.2, label="Output h(t)")
            axes[0].set_title("Laplace Transform Simulation", fontweight='bold')
            axes[0].set_xlabel("Time (s)", fontsize=11)
            axes[0].set_ylabel("Water Level / Input", fontsize=11)
            axes[0].legend(fontsize=10)
            axes[0].grid(True, alpha=0.3)

            # Euler subplot
            axes[1].plot(system.vars.t, u[1], 'b--', lw=1.8, label="Input u(t)")
            axes[1].plot(system.vars.t, c_h_laplace, color=colors[idx], lw=2.2, label="Output h(t)")
            axes[1].set_title("Corrupted Laplace Transform Simulation", fontweight='bold')
            axes[1].set_xlabel("Time (s)", fontsize=11)
            axes[1].set_ylabel("Water Level / Input", fontsize=11)
            axes[1].legend(fontsize=10)
            axes[1].grid(True, alpha=0.3)

            plt.tight_layout()
            plt.show()
    return Metrics

Metrics = simulate_configuration([[0.2,1]])
    
