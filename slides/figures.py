"""Create the figures for the slides. Run with: make figures"""
import itertools
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import optimize
from scipy.sparse import diags, identity, kron
from scipy.sparse.linalg import spsolve
from scipy.spatial.distance import cdist
from sklearn.cluster import KMeans, SpectralClustering
from sklearn.datasets import make_blobs, make_moons

OUT = Path(__file__).parent / "figures"
RED, TEAL, GRAY = "#C8102E", "#00866C", "#888B8D"
plt.rcParams.update({
    "font.size": 15, "lines.linewidth": 2.5, "savefig.dpi": 160,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.prop_cycle": plt.cycler(color=[RED, TEAL, "#54585A", "#D89B00"]),
})


def save(name):
    plt.tight_layout()
    plt.savefig(OUT / f"{name}.png")
    plt.close()


def basic_plots():
    x = np.linspace(0, 10, 100)
    plt.figure(figsize=(5, 4))
    plt.plot(x, np.sin(x), label="sin")
    plt.plot(x, np.cos(x), "--", label="cos")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend(loc="lower left", framealpha=1)
    save("line")

    rng = np.random.default_rng(0)
    x, y = rng.random(50), rng.random(50)
    plt.figure(figsize=(5, 4))
    plt.scatter(x, y, s=300 * y, c=x, alpha=0.6)
    plt.colorbar(label="x")
    save("scatter")

    z = rng.normal(size=1000)
    t = np.linspace(-4, 4, 200)
    plt.figure(figsize=(5, 4))
    plt.hist(z, bins=30, density=True, alpha=0.5, color=GRAY)
    plt.plot(t, np.exp(-t**2 / 2) / np.sqrt(2 * np.pi))
    save("histogram")

    plt.figure(figsize=(5, 4))
    plt.bar(["A", "B", "C", "D"], [5, 7, 3, 8], color=TEAL)
    plt.ylabel("value")
    save("bar")

    h = 10.0 ** -np.arange(1, 9)
    err = abs((np.exp(h) - 1) / h - 1)
    fig, ax = plt.subplots(2, 1, figsize=(5, 5))
    ax[0].plot(h, err, "o-")
    ax[1].loglog(h, err, "o-")
    ax[1].set_xlabel("h")
    save("subplots")


def curve_fit():
    def model(x, a, b):
        return a * np.sin(b * x)

    rng = np.random.default_rng(0)
    x = np.linspace(0, 10, 100)
    y = model(x, 3.5, 1.5) + rng.normal(size=100)
    good, _ = optimize.curve_fit(model, x, y, p0=[3, 1.4])
    bad, _ = optimize.curve_fit(model, x, y, p0=[3, 3])
    plt.figure(figsize=(9, 4))
    plt.plot(x, y, "o", color=GRAY, alpha=0.6, label="data")
    plt.plot(x, model(x, *good), label="p0 = [3, 1.4]")
    plt.plot(x, model(x, *bad), "--", label="p0 = [3, 3]")
    plt.xlabel("x")
    plt.legend(loc="center left", bbox_to_anchor=(1, 0.5), frameon=False)
    save("curve_fit")


def poisson(n):
    """Solve -Laplace(u) = sin(pi x) sin(pi y) on an n x n grid."""
    h = 1 / (n + 1)
    x = np.linspace(h, 1 - h, n)
    X, Y = np.meshgrid(x, x, indexing="ij")
    F = np.sin(np.pi * X) * np.sin(np.pi * Y)
    e = np.ones(n)
    T = diags([-e[1:], 2 * e, -e[1:]], [-1, 0, 1]) / h**2
    A = kron(T, identity(n)) + kron(identity(n), T)
    U = spsolve(A.tocsr(), F.ravel()).reshape(n, n)
    return X, Y, U, np.abs(U - F / (2 * np.pi**2)).max()


def pde():
    X, Y, U, _ = poisson(50)
    fig = plt.figure(figsize=(6, 5))
    ax = fig.add_subplot(projection="3d")
    ax.plot_surface(X, Y, U, cmap="viridis")
    ax.set_xlabel("x", labelpad=10)
    ax.set_ylabel("y", labelpad=10)
    ax.set(xticks=[0, 0.5, 1], yticks=[0, 0.5, 1],
           zticks=[0, 0.02, 0.04])
    ax.set_box_aspect(None, zoom=0.85)
    save("pde_solution")

    n = np.array([10, 20, 40, 80, 160])
    h = 1 / (n + 1)
    err = np.array([poisson(k)[3] for k in n])
    print("convergence orders:", np.log(err[:-1] / err[1:]) / np.log(h[:-1] / h[1:]))
    plt.figure(figsize=(6, 4.6))
    plt.loglog(h, err, "o-", label="error")
    plt.loglog(h, 1.6 * err[0] * (h / h[0])**2, "--", color=GRAY, label="$h^2$")
    plt.xlabel("h")
    plt.legend(frameon=False)
    save("pde_convergence")


def clustering():
    X, _ = make_blobs(n_samples=300, centers=4, cluster_std=0.60, random_state=0)
    km = KMeans(n_clusters=4, n_init=10, random_state=0).fit(X)
    fig, ax = plt.subplots(1, 2, figsize=(10, 4.2))
    ax[0].scatter(X[:, 0], X[:, 1], s=20, color=GRAY)
    ax[0].set_title("data")
    ax[1].scatter(X[:, 0], X[:, 1], s=20, c=km.labels_)
    ax[1].scatter(*km.cluster_centers_.T, c=RED, s=200, marker="X", edgecolor="w")
    ax[1].set_title("clusters and centroids")
    save("kmeans")

    k = range(1, 10)
    inertia = [KMeans(n_clusters=i, n_init=10, random_state=0).fit(X).inertia_
               for i in k]
    plt.figure(figsize=(5, 4))
    plt.plot(k, inertia, "o-")
    plt.axvline(4, color=GRAY, ls=":")
    plt.xlabel("k")
    plt.ylabel("inertia")
    save("elbow")

    X, y = make_moons(n_samples=300, noise=0.05, random_state=0)
    a = KMeans(n_clusters=2, n_init=10, random_state=0).fit_predict(X)
    b = SpectralClustering(n_clusters=2, affinity="nearest_neighbors",
                           random_state=0).fit_predict(X)
    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    for axis, labels, title in zip(ax, (a, b), ("k-means", "spectral clustering")):
        same = max(np.mean(labels == y), np.mean(labels != y))
        print(f"{title}: {100 * same:.0f}% correct")
        for j, marker, color in ((0, "o", RED), (1, "^", TEAL)):
            axis.scatter(*X[labels == j].T, s=22, marker=marker, color=color)
        axis.set_title(title)
    save("moons")


def tsp():
    np.random.seed(0)
    cities = np.random.rand(8, 2)
    D = cdist(cities, cities)

    def length(tour):
        return sum(D[tour[i - 1], tour[i]] for i in range(len(tour)))

    best = min(((0, *p) for p in itertools.permutations(range(1, 8))), key=length)
    near = [0]
    while len(near) < len(D):
        rest = [j for j in range(len(D)) if j not in near]
        near.append(min(rest, key=lambda j: D[near[-1], j]))
    fig, ax = plt.subplots(1, 2, figsize=(10, 4.2))
    for axis, tour, title in ((ax[0], best, "optimal"), (ax[1], near, "nearest neighbor")):
        loop = cities[[*tour, tour[0]]]
        axis.plot(*loop.T, "o-", color=TEAL if title == "optimal" else RED, ms=9)
        axis.plot(*cities[0], "s", color="k", ms=12)
        axis.set_title(f"{title}: {length(tour):.2f}")
        axis.set_aspect("equal")
        print(title, tour, length(tour))
    save("tsp")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    basic_plots()
    curve_fit()
    pde()
    clustering()
    tsp()
