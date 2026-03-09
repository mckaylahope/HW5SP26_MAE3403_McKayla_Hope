import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

A = 4.909e-4
Cd = 0.6
V = 1.473e-4
beta = 2e9
ps = 1.4e7
rho = 850
pa = 1e5
K_valve = 2.1e5
m  = 30.0
y_input = 0.002

def valve_ode(t,z):
    x, xdot, p1, p2 = z

    xddot = 0.0
    p1dot = 0.0
    p2dot = 0.0

    return [xdot, xddot, p1dot, p2dot]

def run_sim():
    t_span = (0.0, 0.1)
    t_eval = np.linspace(t_span[0], t_span[1], 1000)

    z0 = [0.0, 0.0, pa, pa]

    sol = solve_ivp(valve_ode, t_span, z0, t_eval=t_eval, method='RK45')

    t = sol.t
    x = sol.y[0, :]
    p1 = sol.y[2, :]
    p2 = sol.y[3, :]

    plt.figure()
    plt.plot(t,x)
    plt.xlabel('time (s)')
    plt.ylabel('x(m)')
    plt.title('Valve displacement vs time')
    plt.grid(True)

    plt.figure()
    plt.plot(t,p1, label='p1')
    plt.plot(t,p2, label='p2')
    plt.xlabel('time (s)')
    plt.ylabel('Pressure (Pa)')
    plt.title('Pressure p1 and p2 vs time')
    plt.legend()
    plt.grid(True)

    plt.show()

if __name__ == '__main__':
    run_sim()