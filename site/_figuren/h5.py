"""Figuren hoofdstuk 5 – Niet-reagerend evenwicht (fasediagrammen)."""
import numpy as np

from huisstijl import K, achter, figuur, kader, label, pijl, schema  # noqa: F401

# Antoine (log10 p/mmHg, T in °C), NIST/Yaws, geldig ca. 0-150 °C
_ANTOINE = {"benzeen": (6.90565, 1211.033, 220.790), "tolueen": (6.95464, 1344.800, 219.482)}


def _psat(stof, T):
    A, B, C = _ANTOINE[stof]
    return 10 ** (A - B / (T + C)) * 1.01325 / 760  # bar


def _T_bubbel(x, P=1.01325):
    lo, hi = 60.0, 130.0
    for _ in range(60):
        T = (lo + hi) / 2
        if x * _psat("benzeen", T) + (1 - x) * _psat("tolueen", T) > P:
            hi = T
        else:
            lo = T
    return T


# ------------------------------------------------------- fasediagram water
def fasediagram():
    """p-T-fasediagram van water, logaritmische drukas.

    Dampdruklijn: Wagner-Pruss (IAPWS-IF97/IAPWS-95), van tripelpunt tot kritisch punt.
    Sublimatielijn: IAPWS 2011. Smeltlijn: bewust overdreven negatieve helling.
    """
    from matplotlib.ticker import FixedLocator, FixedFormatter
    fig, ax = figuur(6.6, 4.8)
    K0 = 273.15
    Ttp, ptp = 273.16, 611.657
    Tc, pc = 647.096, 22.064e6
    a = [-7.85951783, 1.84408259, -11.7866497, 22.6807411, -15.9618719, 1.80122502]
    T = np.linspace(Ttp, Tc, 400)
    t = 1 - T / Tc
    pv = pc * np.exp(Tc / T * (a[0] * t + a[1] * t**1.5 + a[2] * t**3 + a[3] * t**3.5
                                + a[4] * t**4 + a[5] * t**7.5))
    Ts = np.linspace(190, Ttp, 200)
    th = Ts / Ttp
    ps = ptp * np.exp((-21.2144006 * th**0.00333333333 + 27.3203819 * th**1.20666667
                       - 6.10598130 * th**1.70333333) / th)
    pm = np.logspace(np.log10(ptp), 9, 100)
    Tm = Ttp - 4.0 * np.log10(pm / ptp)          # overdreven: 4 °C per decade druk
    ax.fill_between([Tc - K0, 500], pc, 1e9, color=K.vlak_rood, lw=0)
    ax.semilogy(T - K0, pv, color=K.blauw, lw=2.4)
    ax.semilogy(Ts - K0, ps, color=K.paars, lw=2.4)
    ax.semilogy(Tm - K0, pm, color=K.accent, lw=2.4)
    ax.plot(Ttp - K0, ptp, "o", color=K.tekst, ms=7, zorder=5)
    ax.plot(Tc - K0, pc, "o", color=K.rood, ms=7, zorder=5)
    label(ax, 10, 380, "tripelpunt\n0.01 °C, 612 Pa", K.tekst, fontsize=10, va="top")
    label(ax, Tc - K0 - 10, pc * 1.6, "kritisch punt\n374 °C, 221 bar", K.rood, fontsize=10,
          ha="right", va="bottom")
    patm = 101325
    ax.axhline(patm, color=K.zacht, lw=1, ls=(0, (3, 3)))
    label(ax, 410, patm * 1.3, "1 atm", K.zacht, fontsize=10, va="bottom")
    ax.plot(100, patm, "o", color=K.blauw, ms=6, zorder=5)
    label(ax, 103, patm * 0.75, "kookt bij 100 °C", K.blauw, fontsize=10, va="top")
    label(ax, -88, 1e6, "vast\n(ijs)", K.tekst, fontsize=12.5)
    label(ax, 110, 3e7, "vloeistof", K.tekst, fontsize=12.5)
    label(ax, 220, 2e3, "gas (damp)", K.tekst, fontsize=12.5)
    label(ax, 437, 2.5e8, "superkritisch\nfluïdum", K.rood, fontsize=10.5, ha="center", va="center")
    label(ax, 250, 2.2e5, "dampdruklijn", K.blauw, fontsize=10.5, rotation=0)
    label(ax, -12, 2e8, "smeltlijn", K.accent, fontsize=10.5)
    label(ax, -42, 4, "sublimatielijn", K.paars, fontsize=10)
    tik = [1, 1e3, 1e6, 1e9]
    ax.yaxis.set_major_locator(FixedLocator(tik))
    ax.yaxis.set_major_formatter(FixedFormatter(["1 Pa", "1 kPa", "1 MPa", "1 GPa"]))
    ax.set_xlim(-90, 500)
    ax.set_ylim(1, 1e9)
    ax.set_xlabel("temperatuur (°C)")
    ax.set_ylabel("druk")
    return kader(fig)


# ---------------------------------------------------------- Pxy en Txy
def pxy_benzeen_tolueen():
    """P-x-y bij 90 °C (Raoult) met hefboomlijn voor z = 0.50."""
    fig, ax = figuur(6.4, 4.6)
    T = 90.0
    pA, pB = _psat("benzeen", T), _psat("tolueen", T)
    x = np.linspace(0, 1, 200)
    P = x * pA + (1 - x) * pB
    y = x * pA / P
    ax.fill_between(np.r_[x, y[::-1]], np.r_[P, P[::-1]], color=K.vlak_blauw, lw=0)
    ax.plot(x, P, color=K.blauw, lw=2.4, label="bubbelpuntlijn $P(x)$")
    ax.plot(y, P, color=K.rood, lw=2.4, label="dauwpuntlijn $P(y)$")
    Pz = 0.4 * pA + 0.6 * pB
    yz = 0.4 * pA / Pz
    ax.plot([0.4, yz], [Pz, Pz], color=K.tekst, lw=1.4)
    for xx, k in [(0.4, K.blauw), (0.5, K.tekst), (yz, K.rood)]:
        ax.plot(xx, Pz, "o", color=k, ms=6, zorder=5)
    label(ax, 0.40, Pz - 0.07, "$x_A$=0.40", K.blauw, ha="center", fontsize=10)
    label(ax, 0.50, Pz + 0.03, "$z_A$=0.50", K.tekst, ha="center", fontsize=10)
    label(ax, yz + 0.01, Pz - 0.07, f"$y_A$={yz:.2f}", K.rood, fontsize=10)
    label(ax, 0.50, 1.36, "vloeistof", K.tekst, fontsize=12)
    label(ax, 0.62, 0.62, "damp", K.tekst, fontsize=12)
    label(ax, 0.62, 0.98, "L + V", K.blauw, fontsize=11)
    ax.legend(loc="upper left", fontsize=10)
    ax.set_xlim(0, 1)
    ax.set_ylim(0.4, 1.5)
    ax.set_xlabel("molfractie benzeen $x_A$, $y_A$")
    ax.set_ylabel("druk $P$ (bar)")
    ax.set_title("benzeen–tolueen bij 90 °C", fontsize=12)
    return kader(fig)


def txy_benzeen_tolueen():
    """T-x-y en x-y bij 1 atm (Raoult + Antoine)."""
    fig, (ax, ax2) = figuur(9.6, 4.4, ncols=2)
    x = np.linspace(0, 1, 101)
    T = np.array([_T_bubbel(xi) for xi in x])
    y = x * _psat("benzeen", T) / 1.01325
    ax.fill_between(np.r_[x, y[::-1]], np.r_[T, T[::-1]], color=K.vlak_rood, lw=0)
    ax.plot(x, T, color=K.blauw, lw=2.4, label="bubbelpuntlijn")
    ax.plot(y, T, color=K.rood, lw=2.4, label="dauwpuntlijn")
    label(ax, 0.08, 86, "vloeistof", K.tekst, fontsize=11)
    label(ax, 0.62, 106, "damp", K.tekst, fontsize=11)
    ax.legend(loc="lower left", fontsize=10)
    ax.set_ylim(70, 115)
    ax.set_xlim(0, 1)
    ax.set_xlabel("molfractie benzeen")
    ax.set_ylabel("temperatuur (°C)")
    ax.set_title("$T$–$x$–$y$ bij 1 atm", fontsize=12)
    ax2.plot(x, y, color=K.accent, lw=2.4)
    ax2.plot([0, 1], [0, 1], color=K.zacht, lw=1, ls=(0, (3, 3)))
    label(ax2, 0.55, 0.42, "diagonaal $y = x$", K.zacht, fontsize=10)
    label(ax2, 0.08, 0.72, "evenwichtslijn", K.accent, fontsize=11)
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.set_aspect("equal")
    ax2.set_xlabel("$x$ benzeen (vloeistof)")
    ax2.set_ylabel("$y$ benzeen (damp)")
    ax2.set_title("$x$–$y$-diagram", fontsize=12)
    return kader(fig)


# ----------------------------------------------------- Raoult versus Henry
def raoult_henry():
    """Partiële dampdruk van een component met positieve afwijking (Margules A = 1.2)."""
    fig, ax = figuur(6.4, 4.6)
    A, pstar = 1.2, 1.0
    x = np.linspace(0, 1, 200)
    p = x * np.exp(A * (1 - x) ** 2) * pstar
    H = np.exp(A) * pstar
    ax.plot(x, p, color=K.tekst, lw=2.6, label="werkelijke $p_i$")
    ax.plot(x, x * pstar, color=K.blauw, lw=1.6, ls=(0, (5, 3)), label=r"Raoult: $p_i = x_i\,p_i^*$")
    xs = np.linspace(0, 0.45, 50)
    ax.plot(xs, xs * H, color=K.rood, lw=1.6, ls=(0, (5, 3)), label=r"Henry: $p_i = x_i\,H_i$")
    ax.plot(1, pstar, "o", color=K.blauw, ms=6)
    label(ax, 0.96, pstar + 0.06, "$p_i^*$", K.blauw, ha="right", fontsize=11)
    label(ax, 0.06, 0.05, "verdund: Henry geldt", K.rood, fontsize=10.5)
    label(ax, 0.66, 0.40, "bijna zuiver:\nRaoult geldt", K.blauw, fontsize=10.5)
    ax.legend(loc="upper left", fontsize=10)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1.6)
    ax.set_xlabel("molfractie $x_i$ in de vloeistof")
    ax.set_ylabel(r"partiële druk $p_i\,/\,p_i^*$")
    return kader(fig)


# ------------------------------------------------------------- eutecticum
def eutecticum():
    """Eutectisch diagram Pb-Sn (vereenvoudigd: geen vaste oplosbaarheid)."""
    fig, ax = figuur(6.4, 4.6)
    TPb, TSn, Te, we = 327.5, 232.0, 183.0, 61.9
    ax.plot([0, we], [TPb, Te], color=K.rood, lw=2.4)
    ax.plot([we, 100], [Te, TSn], color=K.rood, lw=2.4)
    ax.plot([0, 100], [Te, Te], color=K.tekst, lw=1.6)
    ax.plot(we, Te, "o", color=K.rood, ms=7, zorder=5)
    label(ax, we, Te - 22, "eutecticum\n61.9 % Sn, 183 °C", K.rood, ha="center", fontsize=10.5, va="top")
    label(ax, 45, 290, "vloeistof", K.tekst, fontsize=12)
    label(ax, 8, 215, "vloeistof\n+ vast Pb", K.blauw, fontsize=10.5)
    label(ax, 84, 190, "L + Sn", K.blauw, fontsize=10)
    label(ax, 30, 120, "vast Pb + vast Sn", K.tekst, fontsize=11)
    label(ax, 1, TPb + 6, "327 °C", K.tekst, fontsize=10)
    label(ax, 99, TSn + 6, "232 °C", K.tekst, fontsize=10, ha="right")
    ax.set_xlim(0, 100)
    ax.set_ylim(50, 360)
    ax.set_xlabel("massa-% tin")
    ax.set_ylabel("temperatuur (°C)")
    return kader(fig)


# ------------------------------------------------------------- ternair
# benaderende LLE-gegevens water (W) – aceton (A) – MIBK (S) bij 25 °C, massafracties (A, W).
# _RAF[i] en _EXT[i] liggen telkens op dezelfde tie-line; het plooipunt sluit beide takken af.
_RAF = [(0.00, 0.98), (0.05, 0.93), (0.10, 0.875), (0.15, 0.82), (0.20, 0.765), (0.25, 0.705),
        (0.30, 0.64), (0.35, 0.57), (0.40, 0.49), (0.44, 0.41)]
_EXT = [(0.00, 0.02), (0.06, 0.025), (0.12, 0.03), (0.19, 0.04), (0.26, 0.05), (0.32, 0.065),
        (0.38, 0.085), (0.43, 0.11), (0.465, 0.145), (0.485, 0.19)]
_PLOOI = (0.49, 0.29)


def _xy(A, W):
    """Driehoek: W linksonder (0,0), S rechtsonder (1,0), A boven."""
    S = 1 - A - W
    return S + A / 2, A * np.sqrt(3) / 2


def _binodaal_punten():
    """Alle steunpunten in volgorde: raffinaattak, plooipunt, extracttak (omgekeerd)."""
    return np.array(_RAF + [_PLOOI] + _EXT[::-1], dtype=float)


def _cr(P, j, t):
    """Centripetale Catmull-Rom-spline door de punten P (in (A, W)), segment j -> j+1, 0 <= t <= 1."""
    n = len(P)
    p0, p1, p2, p3 = P[max(j - 1, 0)], P[j], P[j + 1], P[min(j + 2, n - 1)]
    if j == 0:
        p0 = 2 * p1 - p2
    if j + 2 > n - 1:
        p3 = 2 * p2 - p1

    def tj(ti, a, b):
        return ti + max(np.linalg.norm(b - a), 1e-9) ** 0.5
    t0 = 0.0
    t1 = tj(t0, p0, p1)
    t2 = tj(t1, p1, p2)
    t3 = tj(t2, p2, p3)
    u = t1 + t * (t2 - t1)
    A1 = (t1 - u) / (t1 - t0) * p0 + (u - t0) / (t1 - t0) * p1
    A2 = (t2 - u) / (t2 - t1) * p1 + (u - t1) / (t2 - t1) * p2
    A3 = (t3 - u) / (t3 - t2) * p2 + (u - t2) / (t3 - t2) * p3
    B1 = (t2 - u) / (t2 - t0) * A1 + (u - t0) / (t2 - t0) * A2
    B2 = (t3 - u) / (t3 - t1) * A2 + (u - t1) / (t3 - t1) * A3
    return (t2 - u) / (t2 - t1) * B1 + (u - t1) / (t2 - t1) * B2


def _binodaal():
    P = _binodaal_punten()
    return np.array([_cr(P, j, t) for j in range(len(P) - 1) for t in np.linspace(0, 1, 30)])


def _tie_line(i, t):
    """Tie-line tussen steunpunt i en i+1, met dezelfde parameter t op beide takken (op de spline)."""
    P = _binodaal_punten()
    n = len(P)
    r = _cr(P, i, t)
    e = _cr(P, n - 2 - i, 1 - t)     # extracttak: E_{i+1} -> E_i in de omgekeerde lijst
    return r, e


def _ternair_menging(zA=0.15, zW=0.35):
    """Tie-line door het mengpunt M."""
    best = None
    for i in range(len(_RAF) - 1):
        for t in np.linspace(0, 1, 201):
            r, e = _tie_line(i, t)
            u, v = e - r, np.array([zA, zW]) - r
            d = (u[0] * v[1] - u[1] * v[0]) / np.linalg.norm(u)
            if best is None or abs(d) < best[0]:
                best = (abs(d), r, e)
    return best[1], best[2]


def ternair():
    """Ternair diagram water–aceton–MIBK met binodaal, tie-lines en een extractievoorbeeld."""
    fig, ax = figuur(6.6, 5.8)
    h = np.sqrt(3) / 2
    ax.plot([0, 1, 0.5, 0], [0, 0, h, 0], color=K.tekst, lw=1.4)
    for f in np.arange(0.1, 1.0, 0.1):  # rasterlijnen: constante A, W en S
        for a, b in [((f, 1 - f), (f, 0)), ((0, f), (1 - f, f)), ((0, 1 - f), (1 - f, 0))]:
            p1, p2 = _xy(a[0], a[1]), _xy(b[0], b[1])
            ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=K.rand, lw=0.6, zorder=0)
    B = _binodaal()
    X, Y = zip(*[_xy(a, w) for a, w in B])
    ax.fill(X, Y, color=K.vlak_blauw, lw=0, zorder=1)
    ax.plot(X, Y, color=K.blauw, lw=2.2, zorder=2)
    for (ra, rw), (ea, ew) in list(zip(_RAF, _EXT))[1::2]:
        p1, p2 = _xy(ra, rw), _xy(ea, ew)
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=K.blauw, lw=0.9, alpha=0.8, zorder=2)
    pp = _xy(*_PLOOI)
    ax.plot(*pp, "o", color=K.blauw, ms=6, zorder=4)
    label(ax, pp[0] - 0.03, pp[1] + 0.02, "plooipunt", K.blauw, fontsize=10, ha="right", va="bottom")
    # extractievoorbeeld: F (30 % aceton in water) + S (zuiver MIBK) -> M -> R + E
    F, S, M = _xy(0.30, 0.70), _xy(0.0, 0.0), _xy(0.15, 0.35)
    ax.plot([F[0], S[0]], [F[1], S[1]], color=K.oker, lw=1.4, ls=(0, (4, 3)), zorder=3)
    r, e = _ternair_menging()
    R, E = _xy(*r), _xy(*e)
    ax.plot([R[0], E[0]], [R[1], E[1]], color=K.rood, lw=1.8, zorder=3)
    for P, n, k, dx, dy in [(F, "F", K.oker, -0.05, 0.0), (S, "S", K.oker, 0.035, 0.035),
                            (M, "M", K.oker, 0.0, 0.035),
                            (R, "R", K.rood, -0.05, 0.0), (E, "E", K.rood, 0.045, 0.0)]:
        ax.plot(*P, "o", color=k, ms=6, zorder=5)
        label(ax, P[0] + dx, P[1] + dy, n, k, fontsize=11, ha="center", va="center")
    label(ax, 0.0, -0.04, "water", K.tekst, fontsize=11, ha="center", va="top")
    label(ax, 1.0, -0.04, "MIBK", K.tekst, fontsize=11, ha="center", va="top")
    label(ax, 0.5, h + 0.03, "aceton", K.tekst, fontsize=11, ha="center")
    label(ax, 0.5, 0.06, "twee vloeistoffasen", K.blauw, fontsize=10.5, ha="center")
    label(ax, 0.6, 0.6, "één fase", K.tekst, fontsize=11)
    ax.set_xlim(-0.08, 1.08)
    ax.set_ylim(-0.1, h + 0.08)
    ax.set_aspect("equal")
    ax.axis("off")
    return kader(fig)


def mu_temperatuur():
    """μ(T) bij 1 bar voor ijs, water en damp; helling = -S_m."""
    fig, ax = figuur(6.4, 4.4)
    Tm, Tb = 273.15, 373.15
    S = {"vast": 41.0, "vloeistof": 70.0, "gas": 189.0}
    # kies mu_vloeistof(Tm) = 0; dan mu_vast(Tm) = 0, mu_gas(Tb) = mu_vl(Tb)
    T = np.linspace(200, 450, 300)
    mu_l = -S["vloeistof"] * (T - Tm) / 1000
    mu_s = -S["vast"] * (T - Tm) / 1000
    mu_lb = -S["vloeistof"] * (Tb - Tm) / 1000
    mu_g = mu_lb - S["gas"] * (T - Tb) / 1000
    stabiel = np.minimum(np.minimum(mu_s, mu_l), mu_g)
    for mu, k, nm, x, y in [(mu_s, K.blauw, "vaste stof", 222, -0.6), (mu_l, K.accent, "vloeistof", 322, -6.0),
                            (mu_g, K.rood, "gas", 402, -10.5)]:
        ax.plot(T, mu, color=k, lw=1.3, ls="--")
        label(ax, x, y, nm, k, ha="left", fontsize=11.5)
    ax.plot(T, stabiel, color=K.tekst, lw=3, alpha=0.85)
    for Tx, nm in [(Tm, "smeltpunt\n273 K"), (Tb, "kookpunt\n373 K")]:
        ax.axvline(Tx, color=K.zacht, lw=0.8, ls=":")
        label(ax, Tx + 3, 4.2, nm, K.zacht, fontsize=10.5, va="top")
    ax.set_xlim(200, 450)
    ax.set_ylim(-12, 5)
    ax.set_yticks([])
    ax.set_xlabel("temperatuur $T$ (K)")
    ax.set_ylabel(r"chemische potentiaal $\mu$")
    return kader(fig)


_ANTOINE_MEER = {  # log10 p/mmHg, T in °C (Dortmund/Yaws, ca. 0-150 °C)
    "water": (8.07131, 1730.63, 233.426),
    "ethanol": (8.20417, 1642.89, 230.300),
    "aceton": (7.11714, 1210.595, 229.664),
}


def dampdruk():
    """Dampdruk p*(T) van enkele vloeistoffen; snijpunt met 1 atm = normaal kookpunt."""
    fig, ax = figuur(6.4, 4.4)
    T = np.linspace(0, 120, 300)
    reeks = [("aceton", K.oker, _ANTOINE_MEER["aceton"]), ("benzeen", K.rood, _ANTOINE["benzeen"]),
             ("ethanol", K.groen, _ANTOINE_MEER["ethanol"]), ("tolueen", K.paars, _ANTOINE["tolueen"]),
             ("water", K.blauw, _ANTOINE_MEER["water"])]
    for nm, k, (A, B, C) in reeks:
        p = 10 ** (A - B / (T + C)) * 1.01325 / 760
        Tb = B / (A - np.log10(760)) - C
        ax.plot(T, p, color=k, lw=2.2, label=f"{nm} ({Tb:.0f} °C)")
        ax.plot(Tb, 1.01325, "o", color=k, ms=6, zorder=5)
    ax.legend(loc="upper left", fontsize=10, title="normaal kookpunt", title_fontsize=10)
    ax.axhline(1.01325, color=K.zacht, lw=0.9, ls=":")
    label(ax, 128, 0.97, "1 atm", K.zacht, fontsize=10, va="top", ha="right")
    ax.set_xlim(0, 130)
    ax.set_ylim(0, 2.0)
    ax.set_xlabel("temperatuur (°C)")
    ax.set_ylabel("dampdruk $p^*$ (bar)")
    return kader(fig)


def mengen_G():
    """ΔG_meng/RT voor een ideaal en een regelmatig mengsel (χ = ΔH-parameter / RT)."""
    fig, ax = figuur(6.4, 4.4)
    x = np.linspace(1e-4, 1 - 1e-4, 400)
    ideaal = x * np.log(x) + (1 - x) * np.log(1 - x)
    for chi, k, nm in [(0, K.accent, "ideaal ($\\Delta H_\\mathrm{meng}=0$)"), (1.5, K.oker, "zwak endotherm"),
                       (2.7, K.rood, "sterk endotherm: ontmenging")]:
        g = ideaal + chi * x * (1 - x)
        ax.plot(x, g, color=k, lw=2.2, label=nm)
    # dubbele raaklijn voor chi = 2.7 (symmetrisch: horizontaal door de minima)
    g = ideaal + 2.7 * x * (1 - x)
    i = np.argmin(g[: len(x) // 2])
    ax.plot([x[i], 1 - x[i]], [g[i], g[i]], color=K.rood, lw=1, ls="--")
    ax.plot([x[i], 1 - x[i]], [g[i], g[i]], "o", color=K.rood, ms=6)
    label(ax, 0.5, g[i] - 0.03, "twee fasen", K.rood, ha="center", va="top", fontsize=10.5)
    ax.axhline(0, color=K.as_, lw=0.8)
    label(ax, 0.5, -0.71, r"ideaal ($\Delta H_\mathrm{meng}=0$)", K.accent, ha="center", va="top", fontsize=10.5)
    label(ax, 0.5, -0.335, "zwak endotherm", K.oker, ha="center", va="top", fontsize=10.5)
    label(ax, 0.5, 0.01, "sterk endotherm: ontmenging", K.rood, ha="center", va="bottom", fontsize=10.5)
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.8, 0.12)
    ax.set_xlabel("molfractie $x_B$")
    ax.set_ylabel(r"$\Delta G_\mathrm{meng}/nRT$")
    return kader(fig)


def azeotroop():
    """P-x-y bij constante T voor Margules A = +1.4 en A = -1.4: drukmaximum en drukminimum."""
    fig, axs = figuur(9.6, 4.4, ncols=2)
    pA, pB = 1.0, 0.75
    x = np.linspace(0, 1, 300)
    for ax, A, titel in [(axs[0], 1.4, "positieve afwijking ($\\gamma > 1$)"),
                         (axs[1], -1.4, "negatieve afwijking ($\\gamma < 1$)")]:
        gA, gB = np.exp(A * (1 - x) ** 2), np.exp(A * x ** 2)
        P = x * gA * pA + (1 - x) * gB * pB
        y = x * gA * pA / P
        ax.plot([0, 1], [pB, pA], color=K.zacht, lw=1.2, ls="--")
        ax.plot(x, P, color=K.blauw, lw=2.4, label="bubbelpunt $P(x)$")
        ax.plot(y, P, color=K.rood, lw=2.4, label="dauwpunt $P(y)$")
        i = np.argmax(P) if A > 0 else np.argmin(P)
        ax.plot(x[i], P[i], "o", color=K.tekst, ms=7, zorder=5)
        dy = 0.06 if A > 0 else -0.06
        label(ax, x[i], P[i] + dy, "azeotroop: $x = y$", K.tekst, ha="center",
              va="bottom" if A > 0 else "top", fontsize=10.5)
        label(ax, 0.5, 0.5 * (pA + pB) + (-0.05 if A > 0 else 0.05), "Raoult", K.zacht, ha="center",
              va="top" if A > 0 else "bottom", fontsize=10)
        ax.set_title(titel, fontsize=12)
        ax.set_xlim(0, 1)
        ax.set_xlabel("molfractie $x_A$, $y_A$")
        ax.legend(loc="lower right" if A > 0 else "upper left", fontsize=9.5)
    axs[0].set_ylim(0.6, 1.45)
    axs[1].set_ylim(0.3, 1.1)
    axs[0].set_ylabel("druk $P$ (bar)")
    return kader(fig)


def margules():
    """Activiteitscoëfficiënten volgens Margules (één parameter)."""
    fig, ax = figuur(6.4, 4.2)
    x = np.linspace(0, 1, 200)
    for A, k in [(1.4, K.rood), (-1.4, K.blauw)]:
        ax.plot(x, np.exp(A * (1 - x) ** 2), color=k, lw=2.4)
        ax.plot(x, np.exp(A * x ** 2), color=k, lw=2.4, ls="--")
    ax.axhline(1, color=K.zacht, lw=1)
    label(ax, 0.06, 4.0, "$\\gamma_A^\\infty = e^{A}$", K.rood, fontsize=10.5, va="center")
    label(ax, 0.5, 2.2, "$A = +1.4$", K.rood, ha="center", fontsize=11)
    label(ax, 0.5, 0.3, "$A = -1.4$", K.blauw, ha="center", fontsize=11)
    label(ax, 0.98, 1.08, "ideaal", K.zacht, ha="right", fontsize=10)
    ax.plot([], [], color=K.tekst, lw=2, label="$\\gamma_A$")
    ax.plot([], [], color=K.tekst, lw=2, ls="--", label="$\\gamma_B$")
    ax.legend(loc="upper center", fontsize=10)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 4.3)
    ax.set_xlabel("molfractie $x_A$")
    ax.set_ylabel("activiteitscoëfficiënt $\\gamma$")
    return kader(fig)


# =================================================================== bio-ethanol (nieuwe H3)
# Van Laar voor ethanol (1) - water (2), ln-vorm, gefit op VLE bij 1 atm (Gmehling/DECHEMA-orde)
_VL12, _VL21 = 1.6798, 0.9227
_ANT_EW = {"ethanol": _ANTOINE_MEER["ethanol"], "water": _ANTOINE_MEER["water"]}


def _p_ew(stof, T):
    A, B, C = _ANT_EW[stof]
    return 10 ** (A - B / (T + C)) * 1.01325 / 760  # bar, T in °C


def _gamma_ew(x):
    x = np.asarray(x, dtype=float)
    x2 = 1 - x
    n = _VL12 * x + _VL21 * x2
    return np.exp(_VL12 * (_VL21 * x2 / n) ** 2), np.exp(_VL21 * (_VL12 * x / n) ** 2)


def _T_ew(x, P=1.01325, ideaal=False):
    lo, hi = 50.0, 110.0
    for _ in range(60):
        T = (lo + hi) / 2
        g1, g2 = (1.0, 1.0) if ideaal else _gamma_ew(x)
        if x * g1 * _p_ew("ethanol", T) + (1 - x) * g2 * _p_ew("water", T) > P:
            hi = T
        else:
            lo = T
    return T


def bioethanol_schema():
    """Vereenvoudigde bio-ethanolfabriek: gisting, biercolonne, rectificatie, drogen."""
    import matplotlib.pyplot as plt
    fig, ax = figuur(9.6, 4.4)
    schema(fig, ax)

    def blok(x, y, w, h, tekst, k, fs=10.5):
        ax.add_patch(plt.Rectangle((x, y), w, h, fc=K.achtergrond, ec=k, lw=1.8, zorder=2))
        label(ax, x + w / 2, y + h / 2, tekst, k, ha="center", va="center", fontsize=fs, zorder=3)

    def kolom(x, y, w, h, tekst, k):
        ax.add_patch(plt.Rectangle((x, y), w, h, fc=K.achtergrond, ec=k, lw=1.8, zorder=2))
        for yy in np.linspace(y + 0.3, y + h - 0.3, 6):
            ax.plot([x + 0.08, x + w - 0.08], [yy, yy], color=k, lw=0.8, zorder=3)
        label(ax, x + w / 2, y + h + 0.12, tekst, k, ha="center", va="bottom", fontsize=10.5)

    blok(0.0, 0.9, 1.7, 1.5, "gisting\n32 °C\nsuiker → ethanol\n+ CO$_2$", K.groen, fs=10)
    kolom(2.6, 0.4, 0.8, 2.6, "biercolonne", K.blauw)
    kolom(4.6, 0.4, 0.8, 2.6, "rectificatie", K.paars)
    blok(6.6, 1.15, 1.3, 1.0, "drogen", K.oker)
    k = K.zacht
    # gisting -> biercolonne (beslag)
    ax.plot([1.7, 2.6], [1.65, 1.65], color=k, lw=2)
    pijl(ax, (2.3, 1.65), (2.55, 1.65), k, lw=2)
    label(ax, 2.15, 1.75, "beslag\n10 vol%", K.tekst, ha="center", va="bottom", fontsize=9.5)
    # CO2-afgas
    pijl(ax, (0.85, 2.4), (0.85, 3.25), K.groen, lw=2)
    label(ax, 0.95, 3.05, "CO$_2$ + wat\nethanoldamp", K.groen, va="center", fontsize=9.5)
    # biercolonne top -> rectificatie
    ax.plot([3.4, 4.6], [2.6, 2.6], color=k, lw=2)
    pijl(ax, (4.3, 2.6), (4.55, 2.6), k, lw=2)
    label(ax, 4.0, 2.7, "damp\n≈ 50 vol%", K.tekst, ha="center", va="bottom", fontsize=9.5)
    # spoeling
    pijl(ax, (3.0, 0.4), (3.0, -0.1), k, lw=2)
    label(ax, 3.1, -0.05, "spoeling (water,\ngist, vezels)", K.zacht, va="center", fontsize=9.5)
    # rectificatie top -> drogen
    ax.plot([5.4, 6.6], [1.65, 1.65], color=k, lw=2)
    pijl(ax, (6.3, 1.65), (6.55, 1.65), k, lw=2)
    label(ax, 6.0, 1.75, "95.6 m%\n(azeotroop)", K.paars, ha="center", va="bottom", fontsize=9.5)
    pijl(ax, (5.0, 0.4), (5.0, -0.1), k, lw=2)
    label(ax, 5.1, -0.05, "water", K.zacht, va="center", fontsize=9.5)
    # product
    pijl(ax, (7.9, 1.65), (8.6, 1.65), K.oker, lw=2.6)
    label(ax, 8.65, 1.65, "≥ 99.7 m%\nnaar E10", K.oker, va="center", fontsize=10)
    ax.set_xlim(-0.2, 9.6)
    ax.set_ylim(-0.4, 3.6)
    return kader(fig)


def ethanol_tank():
    """Ethanol in de dampruimte van een tank bij 1 atm, met beide explosiegrenzen."""
    fig, ax = figuur(6.4, 4.4)
    T = np.linspace(-10, 55, 300)
    vol = _p_ew("ethanol", T) / 1.01325 * 100
    ax.axhspan(3.3, 19, color=K.vlak_rood, lw=0)
    for g in (3.3, 19):
        ax.axhline(g, color=K.rood, lw=1, ls=(0, (4, 3)))
    label(ax, -9, 3.6, "onderste explosiegrens 3.3 vol%", K.rood, fontsize=10, va="bottom")
    label(ax, -9, 19.3, "bovenste explosiegrens 19 vol%", K.rood, fontsize=10, va="bottom")
    label(ax, -9, 11, "explosief mengsel met lucht\n(3.3 tot 19 vol%)", K.rood, fontsize=10.5)
    label(ax, -9, 28, "te rijk: te weinig zuurstof", K.zacht, fontsize=10.5)
    label(ax, -9, 1.6, "te arm", K.zacht, fontsize=10.5)
    ax.plot(T, vol, color=K.groen, lw=2.6)
    label(ax, 36, 26, "verzadigde\nethanoldamp", K.groen, fontsize=10.5, ha="right")
    Tf = 10.9
    ax.plot(Tf, 3.3, "o", color=K.tekst, ms=7, zorder=5)
    label(ax, Tf + 1.2, 2.6, "11 °C", K.tekst, fontsize=10.5, va="top")
    Tu = 41.5
    ax.plot(Tu, 19, "o", color=K.tekst, ms=7, zorder=5)
    label(ax, Tu + 1.2, 18.4, "42 °C", K.tekst, fontsize=10.5, va="top")
    ax.plot(20, _p_ew("ethanol", 20) / 1.01325 * 100, "o", color=K.groen, ms=7, zorder=5)
    label(ax, 19, 6.6, "20 °C: 5.8 vol%", K.groen, fontsize=10.5, ha="right")
    ax.set_xlim(-10, 55)
    ax.set_ylim(0, 32)
    ax.set_xlabel("temperatuur in de tank (°C)")
    ax.set_ylabel("ethanol in de dampruimte (vol%)")
    return kader(fig)


def clausius_clapeyron():
    """ln p* tegen 1/T voor water en ethanol: bijna rechte lijnen met helling -ΔH_vap/R."""
    fig, ax = figuur(6.4, 4.4)
    Tc = np.linspace(0, 120, 200)
    inv = 1000 / (Tc + 273.15)
    for stof, k in [("ethanol", K.groen), ("water", K.blauw)]:
        ax.plot(inv, np.log(_p_ew(stof, Tc)), color=k, lw=2.6)
    label(ax, 2.62, np.log(_p_ew("ethanol", 108)) + 0.15, "ethanol", K.groen, fontsize=11.5)
    label(ax, 2.56, 0.05, "water", K.blauw, fontsize=11.5, va="top")
    ax.axhline(np.log(1.01325), color=K.zacht, lw=0.9, ls=":")
    label(ax, 3.62, np.log(1.01325) + 0.1, "1 atm", K.zacht, fontsize=10)
    # helling aanduiden bij water
    x1, x2 = 2.8, 3.2
    y1, y2 = np.log(_p_ew("water", 1000 / x1 - 273.15)), np.log(_p_ew("water", 1000 / x2 - 273.15))
    ax.plot([x1, x2, x2], [y1, y1, y2], color=K.blauw, lw=1, ls=(0, (3, 2)))
    label(ax, x2 + 0.03, -1.05, r"helling $= -\Delta H_\mathrm{vap}/R$", K.blauw, fontsize=10.5,
          va="center")
    sec = ax.secondary_xaxis("top", functions=(lambda u: 1000 / np.maximum(u, 1e-6) - 273.15,
                                               lambda t: 1000 / (np.asarray(t) + 273.15)))
    sec.set_xticks([0, 20, 40, 60, 80, 100, 120])
    sec.set_xlabel("temperatuur (°C)")
    ax.set_xlim(2.52, 3.68)
    ax.set_xlabel(r"$1000/T$ (K$^{-1}$)")
    ax.set_ylabel(r"$\ln(p^*/\mathrm{bar})$")
    return kader(fig)


def raoult_lijnen():
    """Partiële drukken en totale druk volgens Raoult, benzeen-tolueen bij 90 °C."""
    fig, ax = figuur(6.4, 4.4)
    pA, pB = _psat("benzeen", 90.0), _psat("tolueen", 90.0)
    x = np.linspace(0, 1, 50)
    ax.plot(x, x * pA + (1 - x) * pB, color=K.tekst, lw=2.6, label="totale druk $P = p_\\mathrm{benzeen} + p_\\mathrm{tolueen}$")
    ax.plot(x, x * pA, color=K.rood, lw=2.2, label=r"$p_\mathrm{benzeen} = x\,p^*_\mathrm{benzeen}$")
    ax.plot(x, (1 - x) * pB, color=K.blauw, lw=2.2, label=r"$p_\mathrm{tolueen} = (1-x)\,p^*_\mathrm{tolueen}$")
    ax.legend(loc="upper left", fontsize=10)
    xa = 0.40
    for v, k in [(xa * pA, K.rood), ((1 - xa) * pB, K.blauw), (xa * pA + (1 - xa) * pB, K.tekst)]:
        ax.plot(xa, v, "o", color=k, ms=6, zorder=5)
    ax.axvline(xa, color=K.zacht, lw=0.8, ls=":")
    label(ax, xa + 0.01, 0.02, "$x$ = 0.40", K.zacht, fontsize=10)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1.75)
    ax.set_xlabel("molfractie benzeen in de vloeistof $x$")
    ax.set_ylabel("druk (bar)")
    ax.set_title("benzeen–tolueen bij 90 °C", fontsize=12)
    return kader(fig)


def ethanol_water_reeel():
    """(a) partiële druk ethanol bij 32 °C: werkelijk, Raoult, Henry. (b) γ volgens Van Laar."""
    fig, (ax, ax2) = figuur(9.6, 4.2, ncols=2)
    T = 32.0
    x = np.linspace(0, 1, 300)
    g1, g2 = _gamma_ew(x)
    pe = _p_ew("ethanol", T)
    ax.plot(x, x * g1 * pe * 1000, color=K.groen, lw=2.6, label="werkelijk (Van Laar)")
    ax.plot(x, x * pe * 1000, color=K.zacht, lw=1.6, ls=(0, (5, 3)), label=r"Raoult: $x\,p^*$")
    xs = np.linspace(0, 0.25, 50)
    ax.plot(xs, xs * np.exp(_VL12) * pe * 1000, color=K.rood, lw=1.6, ls=(0, (5, 3)),
            label=r"Henry: $x\,H$")
    ax.axvline(0.033, color=K.oker, lw=1, ls=":")
    label(ax, 0.045, 125, "beslag\n$x$ = 0.033", K.oker, fontsize=10, va="top")
    ax.legend(loc="lower right", fontsize=9.5)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 130)
    ax.set_xlabel("molfractie ethanol $x$")
    ax.set_ylabel("partiële druk ethanol (mbar)")
    ax.set_title("(a) ethanol boven water, 32 °C", fontsize=12)
    ax2.plot(x, g1, color=K.groen, lw=2.4)
    ax2.plot(x, g2, color=K.blauw, lw=2.4)
    ax2.axhline(1, color=K.zacht, lw=1)
    label(ax2, 0.12, 3.6, r"$\gamma_\mathrm{ethanol}$", K.groen, fontsize=12)
    label(ax2, 0.70, 2.25, r"$\gamma_\mathrm{water}$", K.blauw, fontsize=12)
    label(ax2, 0.98, 0.85, "ideaal", K.zacht, ha="right", fontsize=10, va="top")
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 5.6)
    ax2.set_xlabel("molfractie ethanol $x$")
    ax2.set_ylabel(r"activiteitscoëfficiënt $\gamma$")
    ax2.set_title("(b) Van Laar", fontsize=12)
    return kader(fig)


def txy_ethanol_water():
    """T-x-y en x-y van ethanol-water bij 1 atm (Van Laar + Antoine), met Raoult ter vergelijking."""
    fig, (ax, ax2) = figuur(9.6, 4.6, ncols=2)
    x = np.linspace(0, 1, 201)
    T = np.array([_T_ew(xi) for xi in x])
    g1, _ = _gamma_ew(x)
    y = x * g1 * _p_ew("ethanol", T) / 1.01325
    Ti = np.array([_T_ew(xi, ideaal=True) for xi in x])
    yi = x * _p_ew("ethanol", Ti) / 1.01325
    ax.fill_between(np.r_[x, y[::-1]], np.r_[T, T[::-1]], color=K.vlak_rood, lw=0)
    ax.plot(x, Ti, color=K.zacht, lw=1.1, ls=(0, (4, 3)))
    ax.plot(yi, Ti, color=K.zacht, lw=1.1, ls=(0, (4, 3)))
    ax.plot(x, T, color=K.blauw, lw=2.4, label="bubbelpuntlijn")
    ax.plot(y, T, color=K.rood, lw=2.4, label="dauwpuntlijn")
    ia = int(np.argmin(abs(x - 0.90)))
    ax.plot(x[ia], T[ia], "o", color=K.tekst, ms=7, zorder=5)
    label(ax, 0.97, 84.0, "azeotroop\n$x$ ≈ 0.90, 78.2 °C", K.tekst, ha="right", va="bottom", fontsize=10)
    pijl(ax, (0.92, 83.8), (x[ia], T[ia] + 0.5), K.tekst, lw=1.1)
    xb = 0.033
    Tb = _T_ew(xb)
    yb = xb * _gamma_ew(xb)[0] * _p_ew("ethanol", Tb) / 1.01325
    ax.plot([xb, yb], [Tb, Tb], color=K.oker, lw=1.6)
    ax.plot([xb, yb], [Tb, Tb], "o", color=K.oker, ms=6, zorder=5)
    label(ax, 0.30, 97.0, f"beslag: kookt bij {Tb:.0f} °C,\neerste damp $y$ = {yb:.2f}", K.oker,
          fontsize=9.5, va="bottom")
    label(ax, 0.72, 88, "damp", K.tekst, fontsize=11)
    label(ax, 0.06, 80.5, "vloeistof", K.tekst, fontsize=11)
    ax.plot([], [], color=K.zacht, lw=1.1, ls=(0, (4, 3)), label="Raoult (ideaal)")
    ax.legend(loc="upper right", fontsize=9.5)
    ax.set_xlim(0, 1)
    ax.set_ylim(76, 101)
    ax.set_xlabel("molfractie ethanol $x$, $y$")
    ax.set_ylabel("temperatuur (°C)")
    ax.set_title("(a) $T$–$x$–$y$ bij 1 atm", fontsize=12)
    ax2.plot(x, y, color=K.accent, lw=2.4)
    ax2.plot(x, yi, color=K.zacht, lw=1.1, ls=(0, (4, 3)))
    ax2.plot([0, 1], [0, 1], color=K.zacht, lw=1)
    ax2.plot(x[ia], x[ia], "o", color=K.tekst, ms=6, zorder=5)
    label(ax2, x[ia] - 0.03, x[ia] + 0.02, "azeotroop", K.tekst, ha="right", fontsize=10)
    label(ax2, 0.08, 0.72, "evenwichtslijn", K.accent, fontsize=11)
    label(ax2, 0.55, 0.45, "diagonaal $y = x$", K.zacht, fontsize=10)
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.set_aspect("equal")
    ax2.set_xlabel("$x$ ethanol (vloeistof)")
    ax2.set_ylabel("$y$ ethanol (damp)")
    ax2.set_title("(b) $x$–$y$-diagram", fontsize=12)
    return kader(fig)


def colligatief_mu():
    """μ(T) van zuiver oplosmiddel en van de oplossing: lager vriespunt, hoger kookpunt."""
    fig, ax = figuur(6.6, 4.6)
    T = np.linspace(-1, 11, 300)          # schematische temperatuuras
    Tm, Tb = 3.0, 8.0
    Ss, Sl, Sg = 0.25, 0.6, 1.6
    mu_s = -Ss * (T - Tm)
    mu_l = -Sl * (T - Tm)
    mu_g = -Sl * (Tb - Tm) - Sg * (T - Tb)
    d = 0.55                               # daling door de opgeloste stof: RT ln x
    ax.plot(T, mu_s, color=K.blauw, lw=2.2)
    ax.plot(T, mu_g, color=K.rood, lw=2.2)
    ax.plot(T, mu_l, color=K.accent, lw=1.6, ls=(0, (5, 3)))
    ax.plot(T, mu_l - d, color=K.accent, lw=2.6)
    label(ax, -0.8, 0.45, "vaste stof", K.blauw, fontsize=11, va="top")
    label(ax, 9.3, -6.4, "damp", K.rood, fontsize=11)
    label(ax, 9.4, -Sl * (9.4 - Tm) - d - 0.25, "oplossing", K.accent, fontsize=11, rotation=np.degrees(np.arctan(-Sl)), rotation_mode="anchor", transform_rotates_text=True, va="top")
    label(ax, 9.4, -Sl * (9.4 - Tm) + 0.15, "zuiver", K.accent, fontsize=10, rotation=np.degrees(np.arctan(-Sl)), rotation_mode="anchor", transform_rotates_text=True, va="bottom")
    pijl(ax, (5.5, -Sl * (5.5 - Tm)), (5.5, -Sl * (5.5 - Tm) - d), K.accent, lw=1.4)
    label(ax, 5.4, -2.3, r"$RT\ln x_\mathrm{opl}$", K.accent, fontsize=10.5, ha="right", va="top")
    Tm2 = Tm - d / (Sl - Ss)
    Tb2 = Tb + d / (Sg - Sl)
    for Tx, k in [(Tm, K.zacht), (Tb, K.zacht)]:
        ax.axvline(Tx, color=k, lw=0.8, ls=":")
    for Tx in (Tm2, Tb2):
        ax.axvline(Tx, color=K.accent, lw=0.8, ls=":")
    ax.annotate("", xy=(Tm2, -7.6), xytext=(Tm, -7.6),
                arrowprops=dict(arrowstyle="-|>", color=K.blauw, lw=1.6, shrinkA=0, shrinkB=0))
    label(ax, (Tm + Tm2) / 2, -7.4, r"$\Delta T_f$", K.blauw, ha="center", va="bottom", fontsize=11)
    ax.annotate("", xy=(Tb2, -7.6), xytext=(Tb, -7.6),
                arrowprops=dict(arrowstyle="-|>", color=K.rood, lw=1.6, shrinkA=0, shrinkB=0))
    label(ax, (Tb + Tb2) / 2, -7.4, r"$\Delta T_b$", K.rood, ha="center", va="bottom", fontsize=11)
    label(ax, Tm, 2.3, "vriespunt", K.zacht, ha="center", fontsize=10)
    label(ax, Tb, 2.3, "kookpunt", K.zacht, ha="center", fontsize=10)
    ax.set_xlim(-1, 11)
    ax.set_ylim(-8.2, 3.0)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel("temperatuur $T$")
    ax.set_ylabel(r"chemische potentiaal van het oplosmiddel $\mu$")
    return kader(fig)


def osmose_schema():
    """Osmose: zuiver water en een oplossing gescheiden door een semipermeabel membraan."""
    import matplotlib.pyplot as plt
    fig, ax = figuur(6.6, 4.2)
    schema(fig, ax)
    ax.add_patch(plt.Rectangle((0, 0), 2.0, 2.0, fc=K.vlak_blauw, ec="none", zorder=1))
    ax.add_patch(plt.Rectangle((2.0, 0), 2.0, 3.0, fc=K.vlak_oker, ec="none", zorder=1))
    ax.plot([0, 0, 4, 4], [3.6, 0, 0, 3.6], color=K.tekst, lw=2, zorder=3)
    ax.plot([2, 2], [0, 3.6], color=K.paars, lw=2.4, ls=(0, (2, 1.5)), zorder=3)
    ax.plot([0, 2], [2.0, 2.0], color=K.blauw, lw=1.6, zorder=2)
    ax.plot([2, 4], [3.0, 3.0], color=K.oker, lw=1.6, zorder=2)
    rng = np.random.default_rng(3)
    for _ in range(14):
        ax.plot(rng.uniform(2.15, 3.85), rng.uniform(0.15, 2.85), "o", color=K.oker, ms=5, zorder=4)
    label(ax, 1.0, 1.0, "zuiver\nwater", K.blauw, ha="center", va="center", fontsize=11)
    label(ax, 3.0, 1.2, "oplossing", K.oker, ha="center", va="center", fontsize=11,
          bbox=achter(fc=K.vlak_oker))
    label(ax, 2.0, 3.75, "membraan: water wel,\nopgeloste stof niet", K.paars, ha="center", va="bottom",
          fontsize=10)
    pijl(ax, (1.45, 0.45), (2.55, 0.45), K.blauw, lw=2.2)
    label(ax, 1.4, 0.45, "water", K.blauw, ha="right", va="center", fontsize=10)
    ax.annotate("", xy=(4.35, 3.0), xytext=(4.35, 2.0),
                arrowprops=dict(arrowstyle="<|-|>", color=K.tekst, lw=1.4, shrinkA=0, shrinkB=0))
    ax.plot([4.0, 4.5], [2.0, 2.0], color=K.zacht, lw=0.8, ls=":")
    label(ax, 4.45, 2.5, r"$\Pi = \rho g h$", K.tekst, va="center", fontsize=11.5)
    ax.set_xlim(-0.3, 5.6)
    ax.set_ylim(-0.3, 4.5)
    return kader(fig)


def mu_druk():
    """μ(p) bij constante T: vaste stof en vloeistof lineair (helling V_m), gas gekromd (RT ln p)."""
    fig, ax = figuur(6.4, 4.4)
    p = np.linspace(0.05, 9, 400)
    RT, Vl, Vs = 1.0, 0.15, 0.06          # schematisch: V_gas >> V_vloeistof > V_vast
    pv, pm = 2.0, 6.0                     # dampdruk en smeltdruk bij deze temperatuur
    mu_g = RT * np.log(p / pv)            # gas: gelijk aan vloeistof bij p = pv
    mu_l = Vl * (p - pv)
    mu_s = Vl * (pm - pv) + Vs * (p - pm)  # vaste stof: gelijk aan vloeistof bij p = pm
    stabiel = np.minimum(np.minimum(mu_s, mu_l), mu_g)
    for mu, k, nm, x, y in [(mu_g, K.rood, "gas", 0.35, -2.9), (mu_l, K.accent, "vloeistof", 7.2, 1.12),
                            (mu_s, K.blauw, "vaste stof", 7.4, 0.5)]:
        ax.plot(p, mu, color=k, lw=1.3, ls="--")
        label(ax, x, y, nm, k, fontsize=11.5)
    ax.plot(p, stabiel, color=K.tekst, lw=3, alpha=0.85)
    for px, nm in [(pv, "dampdruk"), (pm, "smeltdruk")]:
        ax.axvline(px, color=K.zacht, lw=0.8, ls=":")
        label(ax, px + 0.1, 1.85, nm, K.zacht, fontsize=10.5, va="top")
    label(ax, 2.4, -2.3, r"helling $V_m = RT/p$:" + "\nsteil bij lage druk,\nvlakker bij hoge druk", K.rood,
          fontsize=10)
    label(ax, 3.3, -0.1, r"helling $V_m$" + "\n(klein, constant)", K.accent, fontsize=10, va="top")
    ax.set_xlim(0, 9)
    ax.set_ylim(-3.2, 1.95)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel("druk $p$ (constante temperatuur)")
    ax.set_ylabel(r"chemische potentiaal $\mu$")
    return kader(fig)


def fasediagram_schema():
    """p-T-fasediagram van CO2 op lineaire assen: zones, drie lijnen, tripelpunt, kritisch punt, Clapeyron-helling."""
    fig, ax = figuur(6.6, 4.8)
    Tt, pt = 216.6, 5.18       # tripelpunt CO2 (K, bar)
    Tc, pc = 304.1, 73.8       # kritisch punt
    K0 = 273.15
    b = np.log(pc / pt) / (1 / Tt - 1 / Tc)          # Clausius-Clapeyron door beide punten
    T = np.linspace(Tt, Tc, 200)
    pv = pt * np.exp(-b * (1 / T - 1 / Tt))
    Ts = np.linspace(170, Tt, 100)
    ps = pt * np.exp(-26100 / 8.314 * (1 / Ts - 1 / Tt))  # sublimatie, dH_sub = 26.1 kJ/mol
    pm = np.linspace(pt, 100, 50)
    Tm = Tt + (pm - pt) / 50.0                          # smeltlijn: ongeveer 50 bar/K
    ax.fill_between([Tc - K0, 60], pc, 100, color=K.vlak_rood, lw=0)
    ax.plot([Tc - K0] * 2, [pc, 100], color=K.rood, lw=0.9, ls=(0, (3, 3)))
    ax.plot([Tc - K0, 60], [pc, pc], color=K.rood, lw=0.9, ls=(0, (3, 3)))
    ax.plot(T - K0, pv, color=K.blauw, lw=2.6)
    ax.plot(Ts - K0, ps, color=K.paars, lw=2.6)
    ax.plot(Tm - K0, pm, color=K.accent, lw=2.6)
    ax.plot(Tt - K0, pt, "o", color=K.tekst, ms=8, zorder=5)
    ax.plot(Tc - K0, pc, "o", color=K.rood, ms=8, zorder=5)
    label(ax, -53, 0.9, "tripelpunt: −56.6 °C, 5.2 bar", K.tekst, fontsize=10)
    label(ax, Tc - K0 - 2, pc + 2, "kritisch punt\n31 °C, 73.8 bar", K.rood, fontsize=10, ha="right",
          va="bottom")
    label(ax, -92, 55, "vast", K.tekst, fontsize=13)
    label(ax, -35, 70, "vloeistof", K.tekst, fontsize=13)
    label(ax, 5, 12, "gas", K.tekst, fontsize=13)
    label(ax, 46, 88, "superkritisch\nfluïdum", K.rood, fontsize=10.5, ha="center", va="center")
    label(ax, -52.5, 95, "smeltlijn", K.accent, fontsize=10.5, va="top")
    label(ax, -99.5, 4.0, "sublimatielijn", K.paars, fontsize=9.5)
    label(ax, 2, 25, "dampdruklijn", K.blauw, fontsize=10.5)
    ax.plot(-78.5, 1.013, "o", color=K.paars, ms=5, zorder=5)
    pijl(ax, (-70, 25), (-77.4, 2.2), K.paars, lw=1.1)
    label(ax, -71, 25.5, "droog ijs:\n−78.5 °C bij 1 atm", K.paars, fontsize=9.5, va="bottom", ha="center")
    # Clapeyron: raaklijn in een punt van de dampdruklijn
    T0 = 263.15
    p0 = pt * np.exp(-b * (1 / T0 - 1 / Tt))
    s = p0 * b / T0 ** 2
    dT = 10
    ax.plot([T0 - K0, T0 - K0 + dT, T0 - K0 + dT], [p0, p0, p0 + s * dT], color=K.tekst, lw=1.1, ls=(0, (3, 2)))
    ax.plot([T0 - K0 - 22, T0 - K0 + dT + 8], [p0 - 22 * s, p0 + (dT + 8) * s], color=K.tekst, lw=1.3, zorder=4)
    label(ax, T0 - K0 + dT / 2, p0 - 1, "d$T$", K.tekst, fontsize=10.5, ha="center", va="top")
    label(ax, T0 - K0 + dT + 1, p0 + s * dT / 2, "d$p$", K.tekst, fontsize=10.5, va="center")
    label(ax, -25, 44, "raaklijn: helling d$p$/d$T$\n(Clapeyron)", K.tekst, fontsize=10, ha="center")
    ax.set_xlim(-100, 60)
    ax.set_ylim(0, 100)
    ax.set_xlabel("temperatuur (°C)")
    ax.set_ylabel("druk (bar)")
    return kader(fig)


def trapjes_ethanol_water():
    """x-y-diagram ethanol-water met evenwichtstrappen bij totale reflux: trappen krimpen naar de azeotroop."""
    fig, ax = figuur(6.4, 6.0)
    x = np.linspace(0, 1, 401)
    T = np.array([_T_ew(xi) for xi in x])
    y = x * _gamma_ew(x)[0] * _p_ew("ethanol", T) / 1.01325
    ax.plot(x, y, color=K.accent, lw=2.4)
    ax.plot([0, 1], [0, 1], color=K.zacht, lw=1)

    def y_van(xi):
        Ti = _T_ew(xi)
        return float(xi * _gamma_ew(xi)[0] * _p_ew("ethanol", Ti) / 1.01325)

    xi = 0.033
    for n in range(1, 13):
        yi = y_van(xi)
        ax.plot([xi, xi, yi], [xi, yi, yi], color=K.oker, lw=1.4)
        if n <= 4:
            label(ax, xi + 0.01, (xi + yi) / 2, f"{n}", K.oker, fontsize=10.5, va="center")
        xi = yi
    ax.plot(0.033, 0.033, "o", color=K.oker, ms=6, zorder=5)
    label(ax, 0.05, 0.02, "beslag", K.oker, fontsize=10.5)
    xa = 0.894
    ax.plot(xa, xa, "o", color=K.tekst, ms=7, zorder=5)
    label(ax, xa - 0.02, xa + 0.04, "azeotroop", K.tekst, fontsize=10.5, ha="right")
    label(ax, 0.40, 0.06, "elke trap = één evenwichtsstap\n(schotel): eerst verdampen,\ndan condenseren",
          K.oker, fontsize=10)
    label(ax, 0.62, 0.50, "diagonaal $y = x$", K.zacht, fontsize=10)
    label(ax, 0.06, 0.66, "evenwichtslijn", K.accent, fontsize=11)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect("equal")
    ax.set_xlabel("$x$ ethanol (vloeistof)")
    ax.set_ylabel("$y$ ethanol (damp)")
    return kader(fig)


def destillatie_stappen():
    """P-x-y benzeen-tolueen bij 90 °C: drie keer verdampen en condenseren, vanuit x = 0.40."""
    fig, ax = figuur(6.4, 4.8)
    pA, pB = 1.36, 0.54
    z = np.linspace(0, 1, 300)
    ax.plot(z, pB + z * (pA - pB), color=K.blauw, lw=2.4)
    ax.plot(z, 1 / (z / pA + (1 - z) / pB), color=K.rood, lw=2.4)
    label(ax, 0.03, 0.75, "bubbelpuntlijn\n(vloeistof)", K.blauw, fontsize=10.5, va="bottom")
    label(ax, 0.30, 0.58, "dauwpuntlijn (damp)", K.rood, fontsize=10.5, va="top")
    x = 0.40
    for n in range(1, 4):
        P = pB + x * (pA - pB)
        y = x * pA / P
        ax.plot(x, P, "o", color=K.blauw, ms=6, zorder=5)
        pijl(ax, (x, P), (y, P), K.oker)
        ax.plot(y, P, "o", color=K.rood, ms=6, zorder=5)
        P2 = pB + y * (pA - pB)
        pijl(ax, (y, P), (y, P2), K.zacht, ls=(0, (3, 2)))
        label(ax, (x + y) / 2, P - 0.012, f"{n}", K.oker, fontsize=11, ha="center", va="top")
        label(ax, y + 0.012, P - 0.012, f"{100 * y:.0f} %", K.rood, fontsize=10, va="top")
        if n == 1:
            label(ax, x - 0.012, P + 0.012, f"{100 * x:.0f} %", K.blauw, fontsize=10, ha="right", va="bottom")
        x = y
    ax.plot(x, pB + x * (pA - pB), "o", color=K.blauw, ms=6, zorder=5)
    label(ax, 0.02, 1.38, "1, 2, 3: tie-line = verdampen (damp in evenwicht met de vloeistof)",
          K.oker, fontsize=10, va="top")
    label(ax, 0.02, 1.32, "stippellijn: de damp volledig condenseren", K.zacht, fontsize=10, va="top")
    ax.set_xlim(0, 1)
    ax.set_ylim(0.5, 1.4)
    ax.set_xlabel("molfractie benzeen ($x$ in vloeistof, $y$ in damp)")
    ax.set_ylabel("druk bij 90 °C (bar)")
    return kader(fig)


def destillatie_ketels():
    """Drie ketels na elkaar: verdampen, condenseren, opnieuw verdampen (benzeen-tolueen, Raoult)."""
    import matplotlib.pyplot as plt
    fig, ax = figuur(9.6, 3.9)
    schema(fig, ax)
    pA, pB = 1.36, 0.54
    xs = [0.40]
    for _ in range(3):
        x = xs[-1]
        xs.append(x * pA / (x * pA + (1 - x) * pB))
    w, h, niveau = 1.5, 1.6, 0.8
    x0s = [0.0, 3.0, 6.0]
    for i, x0 in enumerate(x0s):
        ax.add_patch(plt.Rectangle((x0, 0), w, niveau, fc=K.vlak_blauw, ec="none", zorder=1))
        ax.add_patch(plt.Rectangle((x0, 0), w, h, fc="none", ec=K.tekst, lw=1.8, zorder=2))
        label(ax, x0 + w / 2, niveau / 2, f"vloeistof\n{100 * xs[i]:.0f} % benzeen", K.blauw,
              ha="center", va="center", fontsize=10)
        label(ax, x0 + w / 2, niveau + (h - niveau) / 2, f"damp {100 * xs[i + 1]:.0f} %", K.rood,
              ha="center", va="center", fontsize=10)
        pijl(ax, (x0 + w / 2, -0.75), (x0 + w / 2, -0.08), K.oker, lw=2.2)
        label(ax, x0 + w / 2 + 0.1, -0.55, "warmte", K.oker, fontsize=9.5, va="center")
        # damp rechtsboven naar de koeler in de tussenruimte, condensaat linksboven in de volgende ketel
        xv = x0 + w - 0.3
        xc = x0 + w + 0.7
        xl = x0s[i + 1] + 0.3 if i < 2 else 9.2
        yin = h if i < 2 else 0.9
        ax.plot([xv, xv, xc - 0.4], [h, 2.3, 2.3], color=K.rood, lw=2, zorder=1)
        ax.plot([xc + 0.4, xl, xl], [2.3, 2.3, yin + 0.05], color=K.blauw, lw=2, zorder=1)
        pijl(ax, (xl, yin + 0.4), (xl, yin + 0.02), K.blauw, lw=2)
        ax.add_patch(plt.Rectangle((xc - 0.4, 2.05), 0.8, 0.5, fc=K.achtergrond, ec=K.blauw, lw=1.6,
                                   zorder=3))
        label(ax, xc, 2.3, "koelen", K.blauw, ha="center", va="center", fontsize=9.5, zorder=4)
        label(ax, (x0 + w + (x0s[i + 1] if i < 2 else 8.9)) / 2, 0.9, f"stap {i + 1}", K.tekst,
              ha="center", va="center", fontsize=11)
    # opvangvat
    ax.add_patch(plt.Rectangle((8.9, 0), 0.9, 0.5, fc=K.vlak_blauw, ec="none", zorder=1))
    ax.add_patch(plt.Rectangle((8.9, 0), 0.9, 0.9, fc="none", ec=K.tekst, lw=1.8, zorder=2))
    label(ax, 9.35, -0.15, f"{100 * xs[3]:.0f} %", K.blauw, ha="center", va="top", fontsize=10.5)
    ax.set_xlim(-0.2, 10.0)
    ax.set_ylim(-0.95, 2.8)
    return kader(fig)


def henry_fles():
    """Henry voor CO2 in water: c tegen p_CO2 bij 5, 25 en 35 °C; fles openen en bruisen."""
    fig, ax = figuur(6.4, 4.6)

    def c_co2(p, T):  # g/l; k_H = 0.0338 mol/(l bar) bij 25 °C, d ln k_H/d(1/T) = 2400 K (Sander)
        return 0.0338 * np.exp(2400 * (1 / (T + 273.15) - 1 / 298.15)) * p * 44.0

    p = np.linspace(0, 4.5, 50)
    for T, k, xl in [(5, K.blauw, 2.35), (25, K.accent, 4.05), (35, K.rood, 4.05)]:
        ax.plot(p, c_co2(p, T), color=k, lw=2.4)
        label(ax, xl, c_co2(xl, T) + 0.25, f"{T} °C", k, fontsize=10.5, ha="center", va="bottom")
    c0 = c_co2(3.0, 25)
    ax.axhline(c0, color=K.zacht, lw=0.9, ls=":")
    ax.axvline(1.0, color=K.zacht, lw=1, ls=(0, (4, 3)))
    label(ax, 1.05, 8.6, "druk in een bel\n≈ 1 bar", K.zacht, fontsize=9.5, va="top")
    ax.fill_between([1.0, 4.5], 0, 9, color=K.vlak_oker, lw=0, zorder=0)
    label(ax, 2.6, 0.35, "bellen groeien", K.oker, fontsize=10, ha="center")
    # gesloten fles en het bruisen
    ax.plot(3.0, c0, "o", color=K.accent, ms=8, zorder=5)
    label(ax, 2.95, c0 + 0.35, "gesloten fles\n3 bar, 4.5 g/l", K.accent, fontsize=10, ha="right", va="bottom")
    c1 = c_co2(1.0, 25)
    pijl(ax, (2.9, c_co2(2.9, 25) - 0.15), (1.08, c1 - 0.1), K.oker, lw=2)
    label(ax, 2.05, 1.75, "bruisen", K.oker, fontsize=10.5, rotation=0)
    ax.plot(1.0, c1, "o", color=K.accent, ms=6, zorder=5)
    label(ax, 0.05, 3.3, "daarna langzaam\nplat worden (uren)", K.zacht, fontsize=9.5, va="bottom")
    pijl(ax, (0.4, 3.25), (0.42, 0.72), K.zacht, lw=1.3)
    # dezelfde fles bij 5 en 35 °C
    for T, k in [(5, K.blauw), (35, K.rood)]:
        pT = c0 / c_co2(1.0, T)
        ax.plot(pT, c0, "o", color=k, ms=6, zorder=5)
        label(ax, pT + 0.05, c0 - 0.2, f"{pT:.1f} bar", k, fontsize=9.5, va="top")
    ax.set_xlim(0, 4.5)
    ax.set_ylim(0, 9)
    ax.set_xlabel(r"partiële druk CO$_2$ (bar)")
    ax.set_ylabel(r"opgelost CO$_2$ (g/l)")
    return kader(fig)
