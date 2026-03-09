import numpy as np
import matplotlib.pyplot as plt

g = 32.174

def compute_f(Re, rel_rough):
    if Re <  2000:
        return f_turbulent(Re, rel_rough)
    else:
        f_1 = f_laminar(Re)
        f_cb = f_turbulent(Re, rel_rough)
        alpha = (Re - 2000.0) / 2000.0
        mu_f = f_1 + (f_cb - f_1) * alpha
        sigma_f = 0.2 * mu_f
        return np.random.normal(mu_f, sigma_f)

def head_loss_per_foot(f, V, D_ft):
    return f * V**2 / 2 (2 * g * D_ft)

def main():
    make_moody()

    while True:
        d_in = float(input("Pipe diameter (in):"))
        eps_micro = float(input("Roughness ε (micro-inches):"))
        Q_gpm = float(input("Flow rate (gpm):"))

        D_ft = d_in / 12.0
        eps_ft = eps_micro * 1e-6 / 12.0
        rel_rough = eps_ft / D_ft

        rho = 62.4
        mu = 2.34e-5

        Q_cfs = Q_gpm * 0.002228
        A = np.pi * (D_ft**2) / 4.0
        V = Q_cfs / A

        Re = rho * V * D_ft / mu

        f = compute_f(Re, rel_rough)
        hf_L = head_loss_per_foot(f, V, D_ft)

        print(f"Re = {Re:.2e}, f = {f:.5f}, hf/L = {hf_L:.4f} ft/ft")

        if 2000 <= Re <= 4000:
            marker = '^'
        else:
            marker = 'o'
        plt.loglog(Re, f, marker, markersize=8, color='red')

        plt.pause(0.01)
        again = input("Another point? (y/n): ").strip().lower()
        if again != 'y':
            break
    if __name__ == '__main__':
        main()
