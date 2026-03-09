import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import fsolve

def f_laminar(Re):
    return 64.0 / Re

def colebrook_eq(f,Re, rel_rough):
    return 1.0 / np.sqrt(f) + 2.0 * np.log10(rel_rough / 3.7 + 2.51 / (Re * np.sqrt(f)))

def f_turbulent(Re, rel_rough, f0=0.02):
    sol, = fsolve(colebrook_eq, f0, args=(Re, rel_rough))
    return sol

def make_moody():
    Re_lam = np.logspace(2,3.3,100)
    Re_turb = np.logspace(3.6,8,200)

    rel_rough_list = [0.0,1e-6,1e-5,1e-4,5e-4,1e-3,2e-3,5e-3]

    plt.figure

    f_lam = f_laminar(Re_lam)
    plt.loglog(Re_lam, f_lam, 'k-', label='laminar')

    for eps_d in rel_rough_list:
        if eps_d == 0:
            label = ('smooth')
        else:
            label = f'ε/d={eps_d:g}'
        f_vals = []
        for Re in Re_turb:
            f_vals.append(f_turbulent(Re, eps_d))
        plt.loglog(Re_lam, f_vals, label=label)
    plt.xlabel('Reynolds number Re')
    plt.ylabel('Darcy friction factor f')
    plt.title('Moody Diagram (basic)')
    plt.grid(True, which='both')
    plt.legend()
    plt.show()

if __name__ == "__main__":
    make_moody()