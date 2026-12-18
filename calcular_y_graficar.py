import os
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

BASE = Path(__file__).resolve().parent
GRAFICAS = BASE / "graficas"
GRAFICAS.mkdir(exist_ok=True)


def interp_mf(points, x):
    xs = np.array([p[0] for p in points], dtype=float)
    ys = np.array([p[1] for p in points], dtype=float)
    return float(np.interp(x, xs, ys, left=0.0, right=0.0))


def clip_mf(points, alpha, grid):
    return np.minimum(np.array([interp_mf(points, x) for x in grid]), alpha)


INDICE = {
    "un_poco_crudas": [(0, 1), (4, 1), (6, 0.5), (7, 0)],
    "medio_hechas": [(3, 0), (5, 1), (6, 1), (8, 0)],
    "doraditas": [(5, 0), (7, 1), (10, 1)],
}

TEMP = {
    "baja": [(150, 0), (160, 1), (180, 1), (190, 0)],
    "media": [(170, 0), (190, 1), (210, 1), (230, 0)],
    "alta": [(210, 0), (220, 1), (240, 1), (250, 0)],
}

REGLAS = [
    ("un_poco_crudas", "media"),
    ("medio_hechas", "alta"),
    ("doraditas", "baja"),
]

X_IN = 6.0


def plot_membership(sets, x_range, xlabel, title, outfile, mark=None):
    x = np.linspace(x_range[0], x_range[1], 1000)
    fig, ax = plt.subplots(figsize=(9, 4.5))
    for name, points in sets.items():
        y = [interp_mf(points, xi) for xi in x]
        ax.plot(x, y, linewidth=2, label=name.replace("_", " "))
        px = [p[0] for p in points]
        py = [p[1] for p in points]
        ax.plot(px, py, "o", markersize=4)
    if mark is not None:
        ax.axvline(mark, color="gray", linestyle="--", linewidth=1.2, label=f"x = {mark}")
    ax.set_ylim(-0.05, 1.1)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Grado de pertenencia μ")
    ax.set_title(title)
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(outfile, dpi=150)
    plt.close(fig)


def main():
    plot_membership(
        INDICE,
        (0, 10),
        "Índice cromático",
        "Funciones de pertenencia — entrada (índice cromático)",
        GRAFICAS / "pertenencia_indice_cromatico.png",
        mark=X_IN,
    )
    plot_membership(
        TEMP,
        (150, 250),
        "Temperatura (°C)",
        "Funciones de pertenencia — salida (temperatura del horno)",
        GRAFICAS / "pertenencia_temperatura.png",
    )

    alphas = {name: interp_mf(points, X_IN) for name, points in INDICE.items()}
    print("=== DIFUSIFICACIÓN (x = 6) ===")
    for k, v in alphas.items():
        print(f"  μ_{k}(6) = {v:.4f}")

    grid = np.linspace(150, 250, 10001)
    clipped = {}
    print("\n=== INFERENCIA (mínimo / Mamdani) ===")
    for ant, cons in REGLAS:
        a = alphas[ant]
        clipped[cons] = clip_mf(TEMP[cons], a, grid)
        print(f"  Si {ant} -> {cons}: α = {a:.4f} (recorte de '{cons}' a {a:.4f})")

    agg = np.maximum.reduce(list(clipped.values()))
    print("\n=== AGREGACIÓN (máximo) ===")
    print(f"  μ_agg máx = {agg.max():.4f}")

    max_mu = agg.max()
    max_region = grid[np.isclose(agg, max_mu, atol=1e-6)]
    mom = float((max_region.min() + max_region.max()) / 2)
    print("\n=== DESDIFUSIFICACIÓN ===")
    print(f"  Media de los máximos (MOM): {mom:.4f} °C")
    print(f"  Región de máximos: [{max_region.min():.2f}, {max_region.max():.2f}]")

    dx = grid[1] - grid[0]
    num = np.sum(grid * agg) * dx
    den = np.sum(agg) * dx
    cog = float(num / den)
    print(f"  Centro de gravedad (COG): {cog:.4f} °C")

    fig, ax = plt.subplots(figsize=(9, 4.5))
    for name, y in clipped.items():
        ax.plot(grid, y, linewidth=1.5, linestyle="--", label=f"recorte {name}")
    ax.plot(grid, agg, linewidth=2.5, color="black", label="agregación (max)")
    ax.axvline(mom, color="tab:orange", linestyle=":", linewidth=1.5, label=f"MOM = {mom:.1f} °C")
    ax.axvline(cog, color="tab:green", linestyle="-.", linewidth=1.5, label=f"COG = {cog:.1f} °C")
    ax.set_ylim(-0.05, 1.1)
    ax.set_xlabel("Temperatura (°C)")
    ax.set_ylabel("μ")
    ax.set_title("Agregación y desdifusificación (índice cromático = 6)")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(GRAFICAS / "agregacion_desdifusificacion.png", dpi=150)
    plt.close(fig)

    resultados = BASE / "resultados_calculo.txt"
    with open(resultados, "w", encoding="utf-8") as f:
        f.write("Difusificacion x=6\n")
        for k, v in alphas.items():
            f.write(f"  {k}: {v:.6f}\n")
        f.write(f"MOM: {mom:.6f}\n")
        f.write(f"COG: {cog:.6f}\n")
    print(f"\nGráficas en: {GRAFICAS}")
    print(f"Resultados en: {resultados}")


if __name__ == "__main__":
    main()
