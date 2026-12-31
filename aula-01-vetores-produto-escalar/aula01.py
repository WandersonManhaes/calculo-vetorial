"""Aula 1 - Vetores e produto escalar: confere os exemplos e as questões e gera as figuras."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp


def confere(nome, obtido, esperado=True):
    """Mostra o resultado e interrompe se ele não coincidir com o do texto."""
    if isinstance(obtido, float) or isinstance(esperado, float):
        ok = abs(obtido - esperado) <= 1e-9 * max(1, abs(esperado))
    else:
        ok = obtido == esperado
    print(f"{nome}: {'ok' if esperado is True else esperado}")
    assert ok, f"{nome}: obtido {obtido}, esperado {esperado}"


def V(*c):
    return sp.Matrix(c)


def decompoe(u, v):
    """Partes de u paralela e ortogonal a v."""
    p = u.dot(v) / v.dot(v) * v
    return p, u - p


def graus(u, v):
    return round(float(sp.deg(sp.acos(u.dot(v) / (u.norm() * v.norm())))), 1)


R = sp.Rational
print("--- Teoremas, em 1000 sorteios com 5 componentes ---")
s = np.random.default_rng(1)
cs = tri = perto = True
for _ in range(1000):
    u, v = s.normal(size=(2, 5))
    cs &= abs(u @ v) <= np.linalg.norm(u) * np.linalg.norm(v) + 1e-12
    tri &= np.linalg.norm(u + v) <= np.linalg.norm(u) + np.linalg.norm(v) + 1e-12
    p = (u @ v) / (v @ v) * v
    perto &= abs((u - p) @ v) < 1e-12 and np.linalg.norm(u - p) <= np.linalg.norm(u - s.normal() * v) + 1e-12
confere("Cauchy-Schwarz", bool(cs))
confere("desigualdade triangular", bool(tri))
confere("Teorema 3", bool(perto))

print("\n--- Exemplos ---")
pq = V(3, -1, 6) - V(1, 2, 0)
confere("1", (tuple(pq), pq.norm()), ((2, -3, 6), 7))
confere("2", (V(3, 4).norm(), 60 / 4 * 3, round(60 / 7**0.5, 1)), (5, 45.0, 22.7))
confere("3", graus(V(1, 1, 0), V(0, 1, 1)), 60.0)
ab, ac = V(4, 2, 2) - V(2, 1, 0), V(3, -1, 0) - V(2, 1, 0)
confere("4", (ab.dot(ac), ab.norm() * ac.norm() / 2), (0, 3 * sp.sqrt(5) / 2))
p, n = decompoe(V(5, 1, 2), V(2, 1, 2))
confere("5", (tuple(p), tuple(n)), ((R(10, 3), R(5, 3), R(10, 3)), (R(5, 3), R(-2, 3), R(-4, 3))))
d = V(sp.sqrt(3) / 2, -R(1, 2))
confere("6", (V(0, -100).dot(d), sp.sqrt(100**2 - 50**2)), (50, 50 * sp.sqrt(3)))
F = V(6, 2, -1)
confere("7", (F.dot(V(3, 4, 2)), F.dot(V(3, 0, 0)) + F.dot(V(0, 4, 2))), (24, 24))
p, n = decompoe(V(4, 3, 1) - V(1, 0, 1), V(1, 2, 2))
confere("8", (n.norm(), tuple(V(1, 0, 1) + p)), (3, (2, 2, 3)))
ana, bia, caio = V(5, 3, 1, 1), V(4, 3, 0, 1), V(1, 1, 5, 4)
confere("10", (graus(ana, bia), graus(ana, caio)), (11.3, 64.4))

print("\n--- Questões ---")
u, v = V(2, -1, 2), V(1, 2, -2)
confere("2", (tuple(3 * u - 2 * v), u.norm(), v.norm(), u.dot(v), graus(u, v)), ((4, -7, 10), 3, 3, -4, 116.4))
k = sp.symbols("k")
confere("3", sp.solve(V(k, 2, -1).dot(V(3, k, 10)), k), [2])
confere("4", (V(1, 2, 3).dot(V(-3, 1, 0)), V(2, 0, 1).dot(V(1, 5, -2)), V(1, 1, 1).dot(V(4, -1, 0))), (-1, 0, 3))
confere("5", (graus(V(1, 1, 1), V(1, 0, 0)), graus(V(1, 1, 1), V(1, 1, -1))), (54.7, 70.5))
p, n = decompoe(V(7, 0, -2), V(2, -1, -2))
confere("6", (tuple(p), tuple(n)), ((4, -2, -4), (3, 2, 2)))
p, n = decompoe(V(3, 1, 4) - V(0, 1, 1), V(2, -2, 1))
confere("7", (n.norm(), tuple(V(0, 1, 1) + p)), (3, (2, -1, 2)))
confere("8", (50 * 8 * 12 // 10, -15 * 12, 480 - 180), (480, -180, 300))
confere("9", (sp.sqrt(250**2 - 70**2), round(float(sp.deg(sp.asin(R(70, 250)))), 1), R(360, 240)), (240, 16.3, R(3, 2)))
a, b, c, h = (V(*sp.symbols(f"{letra}1:4")) for letra in "abch")
confere("10", sp.expand((a + b).dot(a + b) - (a - b).dot(a - b) - 4 * a.dot(b)), 0)
confere("11", sp.expand((h - a).dot(c - b) + (h - b).dot(a - c) + (h - c).dot(b - a)), 0)

AZUL, VERM, VERDE, CINZA = "tab:blue", "tab:red", "tab:green", "0.55"


def seta(ax, ini, fim, cor, nome="", desloc=(0, 0), **kw):
    ax.annotate("", fim, ini, arrowprops=dict(arrowstyle="-|>", color=cor, lw=2.2, shrinkA=0, shrinkB=0, mutation_scale=16, **kw))
    if nome:
        m = (np.array(ini) + np.array(fim)) / 2 + desloc
        ax.text(*m, nome, color=cor, fontsize=14, ha="center", va="center")


def limpa(ax, x, y, titulo):
    ax.set(xlim=x, ylim=y, aspect="equal")
    ax.set_title(titulo, fontsize=12)
    ax.axis("off")


U, W, O = np.array([3.0, 0.6]), np.array([1.0, 2.0]), np.zeros(2)
fig1, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4))
seta(a1, O, U, AZUL, r"$\vec{u}$", (0.1, -0.3))
seta(a1, U, U + W, VERM, r"$\vec{v}$", (0.3, 0))
seta(a1, O, W, VERM, r"$\vec{v}$", (-0.3, 0))
seta(a1, W, U + W, AZUL, r"$\vec{u}$", (0, 0.3))
seta(a1, O, U + W, VERDE, r"$\vec{u}+\vec{v}$", (-0.25, 0.4))
limpa(a1, (-0.5, 4.8), (-0.4, 3.1), "Soma: um deslocamento depois do outro")
seta(a2, O, U, AZUL, r"$\vec{u}$", (0.1, -0.3))
seta(a2, O, W, VERM, r"$\vec{v}$", (-0.3, 0))
seta(a2, W, U, VERDE, r"$\vec{u}-\vec{v}$", (0.65, 0.2))
limpa(a2, (-0.5, 4.8), (-0.4, 3.1), "Diferença: da ponta de v à ponta de u")
fig1.tight_layout()

fig2, eixos = plt.subplots(1, 3, figsize=(12, 3.6))
for ax, ang, t in zip(eixos, (45, 90, 135), ("agudo: produto positivo", "reto: produto zero", "obtuso: produto negativo")):
    r = np.radians(ang)
    seta(ax, O, (2.2, 0), VERM, r"$\vec{v}$", (0.2, -0.28))
    seta(ax, O, (2 * np.cos(r), 2 * np.sin(r)), AZUL, r"$\vec{u}$", (-0.28, 0.15 if ang < 100 else -0.12))
    arco = np.linspace(0, r, 60)
    ax.plot(0.5 * np.cos(arco), 0.5 * np.sin(arco), color="black", lw=1)
    ax.text(0.8 * np.cos(r / 2), 0.8 * np.sin(r / 2), r"$\theta$", fontsize=13, ha="center", va="center")
    limpa(ax, (-1.9, 2.5), (-0.5, 2.3), t)
fig2.tight_layout()

fig3, (b1, b2) = plt.subplots(1, 2, figsize=(12, 4))
D = np.array([1.0, 0.25]) / np.hypot(1, 0.25)
U = np.array([2.6, 2.6])
P = (U @ D) * D
for ax in (b1, b2):
    ax.plot(*np.array([-0.4 * D, 4.8 * D]).T, color=CINZA, lw=1)
    ax.plot(*np.array([P - 0.2 * D, P - 0.2 * D + 0.2 * np.array([-D[1], D[0]]), P + 0.2 * np.array([-D[1], D[0]])]).T, color="black", lw=1)
seta(b1, O, U, AZUL, r"$\vec{u}$", (-0.25, 0.2))
seta(b1, O, P, VERDE, r"$\vec{p}$", (0.1, -0.3))
seta(b1, P, U, VERM, r"$\vec{n}$", (0.28, 0.05))
b1.text(*(4.6 * D + [0, -0.35]), r"direção de $\vec{v}$", color=CINZA, fontsize=11, ha="center")
limpa(b1, (-0.6, 5.2), (-0.4, 2.9), "p é a sombra de u na reta de v")
for k in (1.2, 2.1, 4.7):
    b2.plot(*np.array([U, k * D]).T, color=CINZA, ls="--", lw=1.2)
b2.plot(*np.array([U, P]).T, color=VERM, lw=2.4)
b2.plot(*U, "o", color=AZUL)
b2.plot(*P, "o", color=VERDE)
b2.text(P[0] + 0.08, 1.2, "a menor", color=VERM, fontsize=11)
limpa(b2, (-0.6, 5.2), (-0.4, 2.9), "Nenhum ponto da reta está mais perto do que p")
fig3.tight_layout()

fig4, eixos = plt.subplots(1, 2, figsize=(11, 4.6))
for ax, barco, t in zip(eixos, ((0, 4), (-3, 7**0.5)), ("(a) Apontando para a outra margem", "(b) Apontando rio acima")):
    ax.axhspan(0, 60, color="tab:cyan", alpha=0.15)
    ax.axhline(0, color="saddlebrown", lw=3)
    ax.axhline(60, color="saddlebrown", lw=3)
    barco = np.array(barco, float)
    res = barco + (3, 0)
    ax.plot([0, res[0] * 60 / res[1]], [0, 60], ls=":", color=VERDE, lw=2)
    e = 8
    seta(ax, O, e * barco, AZUL)
    seta(ax, e * barco, e * res, VERM)
    seta(ax, O, e * res, VERDE)
    ax.plot(res[0] * 60 / res[1], 60, "o", color=VERDE)
    ax.set(xlim=(-32, 58), ylim=(-4, 66), aspect="equal", xlabel="metros rio abaixo", ylabel="metros da margem")
    ax.set_title(t, fontsize=12)
for cor, nome in ((AZUL, "barco na água"), (VERM, "corrente"), (VERDE, "resultado")):
    eixos[0].plot([], [], color=cor, lw=2.2, label=nome)
eixos[0].legend(loc="lower right", fontsize=9)
fig4.tight_layout()

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
fig2.savefig(Path(__file__).with_name("figura-2.png"), dpi=120, bbox_inches="tight")
fig3.savefig(Path(__file__).with_name("figura-3.png"), dpi=120, bbox_inches="tight")
fig4.savefig(Path(__file__).with_name("figura-4.png"), dpi=120, bbox_inches="tight")
plt.show()
