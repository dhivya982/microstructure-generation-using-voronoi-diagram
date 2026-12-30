import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import Voronoi, voronoi_plot_2d

SIGMA_0 = 25.0  # friction stress, MPa
K_Y = 0.11      # Hall-Petch coefficient, MPa*m^0.5


def polygon_area(vertices):
    """Shoelace formula."""
    x, y = vertices[:, 0], vertices[:, 1]
    return 0.5 * np.abs(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1)))


def grain(n):
    """Return the Voronoi diagram and grain diameters (um) for n seeds."""
    np.random.seed(42)
    points = np.random.rand(n, 2) * 100  # 100 um x 100 um domain
    # periodic boundaries: tile the seeds 3 x 3 so that every original
    # seed gets a closed cell, with no edge effects
    shifts = [(0, 0)] + [(i, j) for i in (-100, 0, 100) for j in (-100, 0, 100) if (i, j) != (0, 0)]
    vor = Voronoi(np.vstack([points + s for s in shifts]))
    diameters = []
    for region_index in vor.point_region[:n]:  # the original seeds only
        vertices = vor.vertices[vor.regions[region_index]]
        diameters.append(2 * np.sqrt(polygon_area(vertices) / np.pi))
    return vor, np.array(diameters)


def yield_strength(diameters):
    """Hall-Petch yield strength (MPa) from the mean diameter in um."""
    return SIGMA_0 + K_Y / np.sqrt(np.mean(diameters) * 1e-6)


def plot(ax, vor, title, color):
    voronoi_plot_2d(vor, ax=ax, show_vertices=False, show_points=True,
                    line_colors=color, point_size=2)
    ax.set(title=title, xlabel="x (um)", ylabel="y (um)",
           xlim=(0, 100), ylim=(0, 100), aspect="equal")


if __name__ == "__main__":
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))
    for ax, n, name, color in zip(axes, (15, 1200), ("coarse", "fine"), ("red", "blue")):
        vor, d = grain(n)
        plot(ax, vor, f"Polycrystalline microstructure: {name}", color)
        print(f"{name}: {len(d)} grains measured, mean d = {d.mean():.2f} um, "
              f"yield strength = {yield_strength(d):.2f} MPa")
    fig.savefig("microstructures.png", dpi=150, bbox_inches="tight")
    plt.show()
