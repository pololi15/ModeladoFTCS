import numpy as np
import matplotlib.pyplot as plt

# =========================
# Utilidades de estabilidad
# =========================

def dt_from_sigma(nu, dx, sigma_target):
    """
    Calcula Δt a partir de un sigma objetivo: sigma = nu * dt / dx^2.
    Recomendado: sigma_target ≤ 0.5 para FTCS-difusión.
    """
    return sigma_target * dx**2 / nu

def sigma_from_dt(nu, dx, dt):
    """Devuelve sigma = nu * dt / dx**2 para diagnóstico."""
    return nu * dt / dx**2

# =========================
# Solucionador difusión 1D
# =========================

def diffusion_1d(nx=41, L=2.0, nu=0.3, sigma=0.2, nt=20, u_left=1.0, u_right=1.0):
    """
    Difusión 1D con FTCS (Forward-Time, Central-Space), 2º orden en espacio.
    - Ajusta dt a partir de sigma para mantener estabilidad.
    - CI: top-hat entre [0.5, 1.0]
    - CC: Dirichlet "naturales" manteniendo bordes fijos (u[0], u[-1]).
    """
    dx = L / (nx - 1)
    dt = dt_from_sigma(nu, dx, sigma)  
    x = np.linspace(0.0, L, num=nx)

    #top-hat sobre [0.5, 1.0]
    u = np.ones(nx)
    mask = (x >= 0.5) & (x <= 1.0)
    u[mask] = 2.0
    
    u[0] = u_left
    u[-1] = u_right

    u_hist = [u.copy()]
    for n in range(nt):
        u_old = u.copy()
        u[1:-1] = u_old[1:-1] + sigma * (u_old[2:] - 2.0*u_old[1:-1] + u_old[:-2])
        u[0] = u_left
        u[-1] = u_right
        u_hist.append(u.copy())
    return x, u_hist, dx, dt

def experimento_grillas(nx_list, L=2.0, nu=0.3, sigma=0.2, nt=20):
    plt.figure(figsize=(7, 4.5))
    x_ref, u0_ref = None, None
    tabla = []
    for nx in nx_list:
        x, u_hist, dx, dt = diffusion_1d(nx=nx, L=L, nu=nu, sigma=sigma, nt=nt)
        if x_ref is None:
            x_ref = x
            u0_ref = u_hist[0]
        u_final = u_hist[-1]
        plt.plot(x, u_final, label=f"nx={nx}, dx={dx:.3f}, dt={dt:.5f}")
        tabla.append(dict(nx=nx, dx=dx, dt=dt, sigma=sigma, nt=nt))
    plt.plot(x_ref, u0_ref, "--", linewidth=2, label="Inicial")
    plt.xlabel("x")
    plt.ylabel("u")
    plt.title(f"Difusión 1D: efecto de refinar la grilla (sigma={sigma}, nt={nt})")
    plt.grid(True)
    plt.legend()
    plt.show()

    print("Resumen de parámetros por grilla:")
    for row in tabla:
        print(row)

def experimento_sigma(nx=81, L=2.0, nu=0.3, sigma_list=(0.1, 0.2, 0.4), nt=20):
    plt.figure(figsize=(7, 4.5))
    x_ref, u0_ref = None, None
    tabla = []
    for sigma in sigma_list:
        x, u_hist, dx, dt = diffusion_1d(nx=nx, L=L, nu=nu, sigma=sigma, nt=nt)
        if x_ref is None:
            x_ref = x
            u0_ref = u_hist[0]
        u_final = u_hist[-1]
        plt.plot(x, u_final, label=f"sigma={sigma}, dt={dt:.5f}")
        tabla.append(dict(nx=nx, dx=dx, dt=dt, sigma=sigma, nt=nt))
    plt.plot(x_ref, u0_ref, "--", linewidth=2, label="Inicial")
    plt.xlabel("x")
    plt.ylabel("u")
    plt.title(f"Difusión 1D: efecto de sigma (nx={nx}, nt={nt})")
    plt.grid(True)
    plt.legend()
    plt.show()

    print("Resumen de parámetros por sigma:")
    for row in tabla:
        print(row)


nx_list = [21, 41, 81, 161]
experimento_grillas(nx_list, L=2.0, nu=0.3, sigma=0.2, nt=20)

experimento_sigma(nx=81, L=2.0, nu=0.3, sigma_list=(0.1, 0.2, 0.4), nt=20)
