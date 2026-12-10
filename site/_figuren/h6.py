"""Figuren hoofdstuk 6 – Reagerend evenwicht."""
import numpy as np

from huisstijl import K, figuur, kader, label, pijl, schema  # noqa: F401

R = 8.314
# SO2 + 1/2 O2 <-> SO3 ; standaardwaarden bij 298 K (NIST), constant verondersteld
_DH, _DS = -98.9e3, -94.0
_Y0 = dict(SO2=0.10, O2=0.11, N2=0.79)
_CP = 32.0  # J/(mol K), gemiddeld voor het gasmengsel
_DTAD = _Y0["SO2"] * -_DH / _CP  # adiabatische temperatuurstijging bij X = 1


def _X_eq(T, P=1.0):
    Kp = np.exp(-(_DH - T * _DS) / (R * T))
    lo, hi = 0.0, 0.999999
    for _ in range(60):
        X = (lo + hi) / 2
        f = X / (1 - X) * np.sqrt((1 - 0.05 * X) / (0.11 - 0.05 * X)) - Kp * np.sqrt(P)
        lo, hi = (X, hi) if f < 0 else (lo, X)
    return X


def _bed(T_in, X_in):
    """Snijpunt van de adiabatische lijn T = T_in + DTAD (X - X_in) met de evenwichtscurve, tot 95 %."""
    Xs = np.linspace(X_in, 1, 2000)
    Ts = T_in + _DTAD * (Xs - X_in)
    Xe = np.array([_X_eq(t) for t in Ts])
    i = np.argmax(Xs >= Xe)
    X_uit = X_in + 0.95 * (Xs[i] - X_in)
    return X_uit, T_in + _DTAD * (X_uit - X_in)


def so2_bedden():
    """Evenwichtsomzetting SO2 -> SO3 en drie adiabatische bedden met tussenkoeling."""
    fig, ax = figuur(6.6, 4.7)
    T = np.linspace(380, 700, 200) + 273.15
    ax.plot(T - 273.15, [_X_eq(t) for t in T], color=K.blauw, lw=2.6)
    label(ax, 640, 0.42, "evenwicht\n(1 bar)", K.blauw, fontsize=11)
    X, T_in = 0.0, 420 + 273.15
    for n in range(3):
        X_uit, T_uit = _bed(T_in, X)
        ax.plot([T_in - 273.15, T_uit - 273.15], [X, X_uit], color=K.rood, lw=2.2)
        label(ax, (T_in + T_uit) / 2 - 273.15 - 8, (X + X_uit) / 2, f"bed {n + 1}", K.rood, fontsize=10.5, ha="right")
        T_nieuw = 430 + 273.15
        if n < 2:
            ax.plot([T_uit - 273.15, T_nieuw - 273.15], [X_uit, X_uit], color=K.accent, lw=1.6, ls=(0, (4, 3)))
        X, T_in = X_uit, T_nieuw
    label(ax, 525, 0.57, "tussenkoeling", K.accent, fontsize=10.5)
    ax.set_xlim(380, 700)
    ax.set_ylim(0, 1.02)
    ax.set_xlabel("temperatuur (°C)")
    ax.set_ylabel("omzetting $X_{\\mathrm{SO_2}}$")
    return kader(fig)


def g_reactiecoordinaat():
    """G van een ideaal gasmengsel A <-> B in functie van de reactiecoördinaat."""
    fig, ax = figuur(6.4, 4.2)
    T, dG0 = 298.15, -3000.0
    xi = np.linspace(1e-4, 1 - 1e-4, 400)
    zonder = xi * dG0
    G = zonder + R * T * ((1 - xi) * np.log(1 - xi) + xi * np.log(xi))
    G, zonder = G / 1e3, zonder / 1e3
    ax.plot(xi, zonder, color=K.zacht, lw=1.3, ls=(0, (4, 3)))
    ax.plot(xi, G, color=K.accent, lw=2.6)
    i = np.argmin(G)
    ax.plot(xi[i], G[i], "o", color=K.accent, ms=7)
    ax.plot([xi[i] - 0.12, xi[i] + 0.12], [G[i], G[i]], color=K.oker, lw=1.4)
    label(ax, xi[i], G[i] - 0.28, f"evenwicht $\\xi_\\mathrm{{eq}}$ = {xi[i]:.2f}\n$\\Delta_rG = 0$",
          K.oker, fontsize=10.5, ha="center", va="top")
    pijl(ax, (0.25, -1.15), (0.40, -1.85), K.accent, 1.4)
    label(ax, 0.06, -1.55, "$\\Delta_rG < 0$:\nreactie loopt\nnaar rechts", K.accent, fontsize=10)
    pijl(ax, (0.985, -3.35), (0.90, -3.72), K.rood, 1.4)
    label(ax, 0.995, -2.15, "$\\Delta_rG > 0$:\nterugreactie", K.rood, fontsize=10, ha="right")
    label(ax, 0.30, -0.35, "zonder menging (rechte)", K.zacht, fontsize=10)
    ax.set_xlim(0, 1)
    ax.set_ylim(-4.7, 0.3)
    ax.set_xlabel("reactiecoördinaat $\\xi$ (mol)")
    ax.set_ylabel("$G - G_\\mathrm{reagentia}$ (kJ)")
    return kader(fig)


def vanthoff_ammoniak():
    """Van 't Hoff-diagram voor N2 + 3 H2 <-> 2 NH3 met constante reactie-enthalpie."""
    fig, ax = figuur(6.4, 4.2)
    dH, lnK1, T1 = -92e3, np.log(6e5), 298.15
    x = np.linspace(1 / 800, 1 / 280, 50)
    lnK = lnK1 - dH / R * (x - 1 / T1)
    ax.plot(x * 1e3, lnK, color=K.accent, lw=2.4)
    for T in (298.15, 700.0):
        y = lnK1 - dH / R * (1 / T - 1 / T1)
        ax.plot(1e3 / T, y, "o", color=K.rood, ms=7)
        dx, ha = (0.07, "left") if T > 500 else (-0.07, "right")
        label(ax, 1e3 / T + dx, y, f"{T:.0f} K: $\\ln K$ = {y:.1f}", K.rood, fontsize=10.5, va="center", ha=ha)
    ax.axhline(0, color=K.zacht, lw=0.8)
    label(ax, 2.35, -6, "helling $-\\Delta_rH^\\circ/R$ = +11 070 K\n(exotherm: $K$ daalt bij hogere $T$)",
          K.accent, fontsize=10.5)
    ax.set_xlim(1.25, 3.6)
    ax.set_ylim(-12, 16)
    ax.set_xlabel("$1000/T$ (K$^{-1}$)")
    ax.set_ylabel("$\\ln K$")
    return kader(fig)


def nh3_druk():
    """Evenwichtsmolfractie NH3 bij 700 K in functie van de druk (stoichiometrische voeding)."""
    fig, ax = figuur(6.4, 4.2)
    Kp = 3e-4

    def y(P):
        lo, hi = 0.0, 0.999999
        for _ in range(60):
            xi = (lo + hi) / 2
            n = 4 - 2 * xi
            f = (2 * xi / n) ** 2 / ((1 - xi) / n * (3 * (1 - xi) / n) ** 3) / P**2 - Kp
            lo, hi = (xi, hi) if f < 0 else (lo, xi)
        return 2 * xi / (4 - 2 * xi)

    P = np.linspace(1, 320, 300)
    ax.axvspan(150, 300, color=K.vlak_accent, lw=0)
    label(ax, 225, 5, "industrieel\n150–300 bar", K.accent, fontsize=10, ha="center")
    ax.plot(P, [100 * y(p) for p in P], color=K.blauw, lw=2.4)
    Pt = [1, 10, 50, 100, 200, 300]
    ax.plot(Pt, [100 * y(p) for p in Pt], "o", color=K.blauw, ms=6)
    label(ax, 20, 44, "700 K, N$_2$ : H$_2$ = 1 : 3\n$K_p \\approx 3\\times10^{-4}$", K.zacht, fontsize=10.5)
    ax.set_xlim(0, 320)
    ax.set_ylim(0, 55)
    ax.set_xlabel("totale druk $P$ (bar)")
    ax.set_ylabel("$y_\\mathrm{NH_3}$ bij evenwicht (%)")
    return kader(fig)


def K_temperatuur():
    """log10 K tegen T voor zes industriële reacties (ΔH° en ΔS° bij 298 K constant verondersteld)."""
    fig, ax = figuur(6.6, 4.4)
    reacties = [  # naam, ΔH (kJ/mol), ΔS (J/mol K), kleur, exo/endo
        ("N$_2$ + 3 H$_2$ → 2 NH$_3$", -92.2, -198.7, K.blauw),
        ("CO + 2 H$_2$ → CH$_3$OH", -90.1, -219.2, K.accent),
        ("2 SO$_2$ + O$_2$ → 2 SO$_3$", -197.8, -188.0, K.paars),
        ("CO + H$_2$O → CO$_2$ + H$_2$", -41.2, -42.1, K.groen),
        ("CH$_4$ + H$_2$O → CO + 3 H$_2$", 206.1, 214.6, K.rood),
        ("CaCO$_3$ → CaO + CO$_2$", 178.3, 160.6, K.oker),
    ]
    T = np.linspace(298, 1300, 300)
    for nm, dH, dS, k in reacties:
        logK = (-(dH * 1e3) / (R * T) + dS / R) / np.log(10)
        ax.plot(T - 273.15, logK, color=k, lw=2.3, label=nm, ls="-" if dH < 0 else "--")
        Tx = dH * 1e3 / dS
        if 298 < Tx < 1300:
            ax.plot(Tx - 273.15, 0, "o", color=k, ms=6, zorder=5)
    ax.axhline(0, color=K.as_, lw=1)
    label(ax, 420, -12, "volle lijn: exotherm, $K$ daalt\nstreepjes: endotherm, $K$ stijgt", K.zacht, fontsize=10)
    ax.legend(loc="upper right", fontsize=9.5)
    ax.set_xlim(25, 1030)
    ax.set_ylim(-15, 25)
    ax.set_xlabel("temperatuur (°C)")
    ax.set_ylabel("$\\log_{10} K$")
    return kader(fig)


# ---------------------------------------------------------------- methanolsynthese
# Standaardwaarden bij 298.15 K (NIST-JANAF): ΔfH (kJ/mol), ΔfG (kJ/mol), S (J/mol K)
_TD = {
    "CO": (-110.53, -137.17, 197.67), "H2": (0.0, 0.0, 130.68), "CH3OH": (-200.66, -161.96, 239.81),
    "CO2": (-393.51, -394.36, 213.74), "H2O": (-241.82, -228.57, 188.83),
}
# Cp = a + bT + cT^2 (J/mol K): tabel H1; CH3OH(g) gefit op NIST (300-800 K)
_CP = {
    "H2": (29.1, -6.1e-4, 1.65e-6), "CO": (27.7, 3.12e-3, 2.47e-6), "CO2": (23.9, 5.21e-2, -2.20e-5),
    "H2O": (31.3, 5.99e-3, 4.12e-6), "CH3OH": (16.8, 9.67e-2, -2.25e-5),
}
_R1 = {"CO": -1, "H2": -2, "CH3OH": 1}            # CO + 2 H2 <-> CH3OH
_R2 = {"CO2": -1, "H2": -1, "CO": 1, "H2O": 1}    # CO2 + H2 <-> CO + H2O


def _lnK(reactie, T, kirchhoff=True):
    """ln K bij T, met constante ΔH/ΔS of met Kirchhoff (Cp-veeltermen)."""
    dH = sum(n * _TD[s][0] for s, n in reactie.items()) * 1e3
    dS = sum(n * _TD[s][2] for s, n in reactie.items())
    if kirchhoff:
        a, b, c = (sum(n * _CP[s][i] for s, n in reactie.items()) for i in range(3))
        T0 = 298.15
        dH = dH + a * (T - T0) + b / 2 * (T**2 - T0**2) + c / 3 * (T**3 - T0**3)
        dS = dS + a * np.log(T / T0) + b * (T - T0) + c / 2 * (T**2 - T0**2)
    return -(dH - T * dS) / (R * T)


def _evenwicht(T, P, n0, start=None):
    """Evenwicht van CO + 2 H2 <-> CH3OH en CO2 + H2 <-> CO + H2O (ideaal gas).

    n0: dict met H2, CO, CO2, M (methanol), W (water), I (inert). Geeft (xi1, xi2, n).
    """
    lnK1 = _lnK(_R1, T) + 2 * np.log(P)
    lnK2 = _lnK(_R2, T)

    def n(x):
        a, b = x
        return dict(H2=n0["H2"] - 2 * a - b, CO=n0["CO"] - a + b, CO2=n0["CO2"] - b,
                    M=n0["M"] + a, W=n0["W"] + b, I=n0["I"])

    twee = n0["CO2"] > 0
    nodig = ("H2", "CO", "M", "CO2", "W") if twee else ("H2", "CO", "M")

    def F(x):
        m = n(x)
        if min(m[k] for k in nodig) <= 0:
            return None
        N = sum(m.values())
        f1 = np.log(m["M"] * N**2 / (m["CO"] * m["H2"] ** 2)) - lnK1
        if not twee:
            return np.array([f1])
        f2 = np.log(m["CO"] * m["W"] / (m["CO2"] * m["H2"])) - lnK2
        return np.array([f1, f2])

    d = 2 if twee else 1
    x = np.zeros(2)
    if start is not None:
        x[:] = start
    else:
        x[:] = [0.3 * n0["CO"] + 0.1 * n0["CO2"], 0.05 * n0["CO2"]]
    if not twee:
        x[1] = 0.0
    if F(x) is None:
        x[0] = 0.01 * n0["CO"] + 0.01 * n0["CO2"]
        x[1] = 0.01 * n0["CO2"] if twee else 0.0
    for _ in range(100):
        f = F(x)
        J = np.zeros((d, d))
        for j in range(d):
            h = np.zeros(2)
            h[j] = 1e-8 * max(1.0, abs(x[j]))
            fj = F(x + h)
            if fj is None:
                h[j] = -h[j]
                fj = F(x + h)
            J[:, j] = (fj - f) / h[j]
        stap = np.zeros(2)
        stap[:d] = np.linalg.solve(J, -f)
        t = 1.0
        while F(x + t * stap) is None:
            t /= 2
        x = x + t * stap
        if np.max(np.abs(t * stap)) < 1e-11:
            break
    return x[0], x[1], n(x)


def _lus(purge, T=523.15, P=80.0):
    """Syntheselus: vers gas + recycle -> reactor in evenwicht -> condensor -> purge."""
    vers = dict(H2=72.0, CO=16.0, CO2=9.0, M=0.0, W=0.0, I=3.0)
    rec = dict(H2=200.0, CO=10.0, CO2=15.0, M=0.0, W=0.0, I=50.0)
    x = None
    for _ in range(400):
        inl = {k: vers[k] + rec[k] for k in vers}
        a, b, m = _evenwicht(T, P, inl, x)
        x = (a, b)
        gas = {k: (0.0 if k in ("M", "W") else v) for k, v in m.items()}
        nieuw = {k: v * (1 - purge) for k, v in gas.items()}
        if max(abs(nieuw[k] - rec[k]) for k in rec) < 1e-7:
            break
        rec = {k: 0.5 * rec[k] + 0.5 * nieuw[k] for k in rec}
    rest = sum(gas.values())
    return dict(omzetting=m["M"] / (vers["CO"] + vers["CO2"]), recycle=sum(rec.values()) / 100,
                inert=gas["I"] / rest)


def methanolfabriek():
    """Vereenvoudigde syntheselus van een methanolfabriek."""
    import matplotlib.pyplot as plt
    fig, ax = figuur(9.6, 4.6)
    schema(fig, ax)

    def blok(x, y, w, h, tekst, k, fs=10):
        ax.add_patch(plt.Rectangle((x, y), w, h, fc=K.achtergrond, ec=k, lw=1.8, zorder=2))
        label(ax, x + w / 2, y + h / 2, tekst, k, ha="center", va="center", fontsize=fs, zorder=3)

    k = K.zacht
    # vers gas -> compressor
    pijl(ax, (-0.1, 1.6), (0.9, 1.6), k, lw=2)
    label(ax, -0.1, 1.72, "vers\nsynthesegas", K.tekst, va="bottom", fontsize=9.5)
    blok(0.9, 1.1, 1.1, 1.0, "compressor\n→ 80 bar", K.tekst)
    # naar voorverwarmer
    pijl(ax, (2.0, 1.6), (2.8, 1.6), k, lw=2)
    blok(2.8, 1.1, 1.2, 1.0, "voor-\nverwarmen\n230 °C", K.oker)
    pijl(ax, (4.0, 1.6), (4.7, 1.6), k, lw=2)
    # reactor: buizen in mantel met kokend water
    ax.add_patch(plt.Rectangle((4.7, 0.3), 1.5, 2.6, fc=K.vlak_blauw, ec=K.blauw, lw=1.8, zorder=2))
    for xx in np.linspace(4.95, 5.95, 5):
        ax.add_patch(plt.Rectangle((xx - 0.07, 0.45), 0.14, 2.3, fc=K.vlak_rood, ec=K.rood, lw=1.0, zorder=3))
    label(ax, 5.45, 3.0, "reactor\nCu/ZnO, 250 °C", K.rood, ha="center", va="bottom", fontsize=10)
    pijl(ax, (4.3, 0.55), (4.7, 0.55), K.blauw, lw=1.6)
    label(ax, 4.25, 0.55, "water", K.blauw, ha="right", va="center", fontsize=9.5)
    pijl(ax, (6.2, 2.75), (6.75, 2.75), K.blauw, lw=1.6)
    label(ax, 6.8, 2.75, "stoom\n40 bar", K.blauw, va="center", fontsize=9.5)
    # reactor -> koeler/scheider
    pijl(ax, (6.2, 1.6), (7.1, 1.6), k, lw=2)
    label(ax, 6.65, 1.45, "5–7 %\nCH$_3$OH", K.tekst, ha="center", va="top", fontsize=9)
    blok(7.1, 1.1, 1.3, 1.0, "koelen\n40 °C +\nscheiden", K.blauw)
    pijl(ax, (7.75, 1.1), (7.75, 0.2), K.groen, lw=2.4)
    label(ax, 7.85, 0.3, "ruwe methanol\n(met water)\nnaar destillatie", K.groen, va="center", fontsize=9.5)
    # recycle
    ax.plot([7.75, 7.75, 1.45, 1.45], [2.1, 3.9, 3.9, 2.1], color=K.accent, lw=1.8, zorder=1)
    pijl(ax, (1.45, 2.6), (1.45, 2.15), K.accent, lw=1.8)
    label(ax, 4.6, 4.0, "recycle: niet-omgezet gas (3 à 4 × de verse stroom)", K.accent,
          ha="center", va="bottom", fontsize=10)
    # purge
    pijl(ax, (7.75, 3.4), (8.6, 3.4), K.oker, lw=1.8)
    label(ax, 8.65, 3.4, "purge\n(inert, H$_2$)\nnaar brander", K.oker, va="center", fontsize=9.5)
    ax.set_xlim(-0.2, 9.8)
    ax.set_ylim(-0.1, 4.5)
    return kader(fig)


def methanol_vanthoff():
    """Van 't Hoff-diagram voor CO + 2 H2 <-> CH3OH: constante ΔH, Kirchhoff en metingen."""
    fig, ax = figuur(6.4, 4.4)
    T = np.linspace(290, 660, 300)
    ax.axvspan(1e3 / (280 + 273.15), 1e3 / (220 + 273.15), color=K.vlak_accent, lw=0)
    label(ax, 1e3 / 523.15, 7.0, "werkvenster\n220–280 °C", K.accent, ha="center", fontsize=10)
    ax.plot(1e3 / T, [_lnK(_R1, t, False) for t in T], color=K.zacht, lw=1.6, ls=(0, (5, 3)))
    ax.plot(1e3 / T, [_lnK(_R1, t) for t in T], color=K.accent, lw=2.6)
    Tm = np.array([473.15, 498.15, 523.15, 548.15, 573.15, 598.15, 623.15])
    ax.plot(1e3 / Tm, (5139 / Tm - 12.621) * np.log(10), "o", color=K.rood, ms=6, zorder=5)
    label(ax, 1.78, -12.6, "gemeten (Graaf e.a.)", K.rood, fontsize=10)
    label(ax, 1.62, 2.0, "stippellijn: constante $\\Delta_rH^\\circ$\n(waarden bij 298 K)", K.zacht, fontsize=10)
    label(ax, 2.62, -6.6, "volle lijn: met $\\Delta_rC_p$\n(Kirchhoff)", K.accent, fontsize=10.5)
    t298 = 298.15
    ax.plot(1e3 / t298, _lnK(_R1, t298), "o", color=K.tekst, ms=6)
    label(ax, 1e3 / t298 - 0.04, _lnK(_R1, t298) + 0.8, "298 K: $K = 2.2\\times10^4$", K.tekst,
          fontsize=10, ha="right", va="bottom")
    ax.axhline(0, color=K.zacht, lw=0.8)
    ax.set_xlim(1.55, 3.5)
    ax.set_ylim(-14, 13)
    ax.set_xlabel("$1000/T$ (K$^{-1}$)")
    ax.set_ylabel("$\\ln K$")
    return kader(fig)


def methanol_druk():
    """Evenwichtsmolfractie methanol tegen de druk, stoichiometrische voeding, vier temperaturen."""
    fig, ax = figuur(6.4, 4.4)
    P = np.linspace(1, 150, 120)
    ax.axvspan(50, 100, color=K.vlak_accent, lw=0)
    label(ax, 75, 3, "moderne\ninstallaties", K.accent, fontsize=10, ha="center")
    kleuren = [K.blauw, K.accent, K.oker, K.rood]
    for (t, kl) in zip((230, 250, 270, 300), kleuren):
        y = []
        x = None
        for p in P:
            a, _, m = _evenwicht(t + 273.15, p, dict(H2=2.0, CO=1.0, CO2=0.0, M=0.0, W=0.0, I=0.0), x)
            x = (a, 0.0)
            y.append(100 * m["M"] / sum(m.values()))
        ax.plot(P, y, color=kl, lw=2.4)
        label(ax, 152, y[-1], f"{t} °C", kl, fontsize=10.5, va="center")
    ax.set_xlim(0, 168)
    ax.set_ylim(0, 65)
    ax.set_xlabel("totale druk $P$ (bar)")
    ax.set_ylabel("$y_\\mathrm{CH_3OH}$ bij evenwicht (%)")
    return kader(fig)


def methanol_co2():
    """Evenwichtsomzetting van de koolstof tot methanol bij 80 bar: CO-voeding tegenover CO2-voeding."""
    fig, ax = figuur(6.4, 4.4)
    T = np.linspace(180, 350, 60)
    for voeding, kl, tekst, pos in (
        (dict(H2=2.0, CO=1.0, CO2=0.0, M=0.0, W=0.0, I=0.0), K.accent, "CO + 2 H$_2$", (300, 52)),
        (dict(H2=3.0, CO=1e-9, CO2=1.0, M=0.0, W=0.0, I=0.0), K.rood, "CO$_2$ + 3 H$_2$", (300, 5)),
    ):
        X = []
        x = None
        for t in T:
            a, b, m = _evenwicht(t + 273.15, 80.0, voeding, x)
            x = (a, b)
            X.append(100 * m["M"] / (voeding["CO"] + voeding["CO2"]))
        ax.plot(T, X, color=kl, lw=2.6)
        label(ax, *pos, tekst, kl, fontsize=11)
    ax.axvspan(220, 280, color=K.vlak_accent, lw=0, zorder=0)
    label(ax, 250, 96, "werkvenster", K.accent, fontsize=10, ha="center", va="top")
    ax.set_xlim(180, 350)
    ax.set_ylim(0, 100)
    ax.set_xlabel("temperatuur (°C)")
    ax.set_ylabel("koolstof omgezet tot methanol (%)")
    return kader(fig)


def methanol_reactor():
    """Evenwichtscurve, adiabatische lijn en gekoelde reactor voor de methanolsynthese bij 80 bar."""
    fig, ax = figuur(6.6, 4.6)
    voeding = dict(H2=76.0, CO=5.0, CO2=5.0, M=0.0, W=0.0, I=14.0)
    T = np.linspace(200, 360, 81)
    yeq, x = [], None
    for t in T:
        a, b, m = _evenwicht(t + 273.15, 80.0, voeding, x)
        x = (a, b)
        yeq.append(100 * m["M"] / sum(m.values()))
    yeq = np.array(yeq)
    ax.plot(T, yeq, color=K.blauw, lw=2.6)
    label(ax, 214, 11.3, "evenwicht\n(80 bar)", K.blauw, fontsize=10.5)
    # adiabatische lijn: 30 K per procent methanol, vanaf 230 °C
    y_ad = (T - 230) / 30
    i = np.argmax(y_ad >= yeq)
    t_s = T[i - 1] + (T[i] - T[i - 1]) * (yeq[i - 1] - y_ad[i - 1]) / ((y_ad[i] - y_ad[i - 1]) - (yeq[i] - yeq[i - 1]))
    y_s = (t_s - 230) / 30
    ts = np.linspace(230, t_s, 50)
    ax.plot(ts, (ts - 230) / 30, color=K.rood, lw=2.4)
    ax.plot(t_s, y_s, "o", color=K.rood, ms=7)
    label(ax, t_s + 4, y_s + 0.2, f"adiabatisch bed:\nstopt bij {y_s:.1f} % en {t_s:.0f} °C", K.rood, fontsize=10)
    # gekoelde reactor (schematisch): opwarmen tot een hete plek, dan terug naar het koelwater
    ax.axvline(250, color=K.groen, lw=1, ls=(0, (4, 3)))
    label(ax, 251.5, 11.6, "kokend water\n40 bar", K.groen, fontsize=9.5)
    s = np.linspace(0, 1, 100)
    y_eq250 = np.interp(250, T, yeq)
    yk = 0.94 * y_eq250 * (1 - np.exp(-3.2 * s)) / (1 - np.exp(-3.2))
    tk = 250 + (230 - 250) * np.exp(-12 * s) + 160 * s * np.exp(-4 * s)
    ax.plot(tk, yk, color=K.groen, lw=2.6)
    label(ax, 268, 7.1, "gekoelde reactor\n(schematisch)", K.groen, fontsize=10.5)
    ax.set_xlim(200, 360)
    ax.set_ylim(0, 13)
    ax.set_xlabel("temperatuur (°C)")
    ax.set_ylabel("$y_\\mathrm{CH_3OH}$ (%)")
    return kader(fig)


def methanol_purge():
    """Koolstofomzetting en recycleverhouding van de methanollus in functie van de purge."""
    fig, ax = figuur(6.6, 4.4)
    p = np.array([0.01, 0.02, 0.03, 0.05, 0.075, 0.1, 0.15, 0.2, 0.3])
    res = [_lus(q) for q in p]
    X = [100 * r["omzetting"] for r in res]
    rr = [r["recycle"] for r in res]
    ax.plot(100 * p, X, color=K.groen, lw=2.6)
    ax.set_xlabel("purge (% van het gas na de condensor)")
    ax.set_ylabel("koolstof omgezet tot methanol (%)", color=K.groen)
    ax.set_ylim(70, 100)
    ax.set_xlim(0, 30)
    ax2 = ax.twinx()
    ax2.plot(100 * p, rr, color=K.rood, lw=2.4, ls=(0, (5, 3)))
    ax2.set_ylabel("recyclestroom / verse stroom", color=K.rood)
    ax2.set_ylim(0, 12)
    ax2.spines["right"].set_visible(True)
    label(ax, 12, 96.5, "omzetting in de hele lus", K.groen, fontsize=10.5)
    label(ax2, 4.0, 7.5, "recyclestroom", K.rood, fontsize=10.5)
    return kader(fig)


# ---------------------------------------------------------------- eiwitdenaturatie
_TM, _HM, _CPD = 350.15, 500e3, 6.5e3  # lysozym (licht zuur): Tm, ΔH(Tm), ΔCp


def _dG_eiwit(T, cp=_CPD):
    return _HM * (1 - T / _TM) + cp * ((T - _TM) - T * np.log(T / _TM))


def eiwit_fractie():
    """Fractie ontvouwen eiwit tegen T: lysozym (ΔH = 500 kJ/mol) tegenover ΔH = 90 kJ/mol."""
    fig, ax = figuur(6.4, 4.4)
    t = np.linspace(30, 120, 400)
    T = t + 273.15
    for dH, kl, tekst, pos in ((500e3, K.rood, "lysozym\n$\\Delta H^\\circ$ = 500 kJ/mol", (82, 0.42)),
                               (90e3, K.blauw, "$\\Delta H^\\circ$ = 90 kJ/mol", (93, 0.70))):
        lnK = -dH / R * (1 / T - 1 / _TM)
        f = 1 / (1 + np.exp(-lnK))
        ax.plot(t, f, color=kl, lw=2.6)
        label(ax, *pos, tekst, kl, fontsize=10.5)
        breedte = 4 * R * _TM**2 / dH
        tm = _TM - 273.15
        ax.plot([tm - breedte / 2, tm + breedte / 2], [0, 1], color=kl, lw=1.1, ls=(0, (3, 3)))
    ax.axvline(_TM - 273.15, color=K.zacht, lw=0.8)
    label(ax, _TM - 273.15 - 1, 0.95, "$T_m$ = 77 °C", K.zacht, fontsize=10, ha="right")
    ax.set_xlim(30, 120)
    ax.set_ylim(0, 1.02)
    ax.set_xlabel("temperatuur (°C)")
    ax.set_ylabel("fractie ontvouwen $f_\\mathrm{D}$")
    return kader(fig)


def eiwit_stabiliteit():
    """Stabiliteitscurve van lysozym met enthalpie- en entropieterm."""
    fig, (ax1, ax2) = figuur(6.6, 5.4, nrows=2, sharex=True, height_ratios=[1, 1.2])
    t = np.linspace(-70, 95, 400)
    T = t + 273.15
    dH = (_HM + _CPD * (T - _TM)) / 1e3
    TdS = T * (_HM / _TM + _CPD * np.log(T / _TM)) / 1e3
    ax1.plot(t, dH, color=K.rood, lw=2.4)
    ax1.plot(t, TdS, color=K.blauw, lw=2.4)
    label(ax1, -66, 480, "$\\Delta H^\\circ$", K.rood, fontsize=11)
    label(ax1, -66, 300, "$T\\Delta S^\\circ$", K.blauw, fontsize=11)
    ax1.axhline(0, color=K.zacht, lw=0.8)
    ax1.set_ylabel("kJ/mol")
    dG = _dG_eiwit(T) / 1e3
    ax2.plot(t, dG, color=K.accent, lw=2.6)
    ax2.plot(t, _HM * (1 - T / _TM) / 1e3, color=K.zacht, lw=1.3, ls=(0, (4, 3)))
    ax2.axhline(0, color=K.zacht, lw=0.8)
    i = np.argmax(dG)
    ax2.plot(t[i], dG[i], "o", color=K.accent, ms=6)
    label(ax2, t[i], dG[i] + 6, f"maximaal bij {t[i]:.0f} °C", K.accent, fontsize=10, ha="center")
    ax2.plot(37, _dG_eiwit(310.15) / 1e3, "o", color=K.oker, ms=6)
    label(ax2, 34, _dG_eiwit(310.15) / 1e3 - 12, "37 °C: 42 kJ/mol", K.oker, fontsize=10, ha="right")
    label(ax2, 74, -14, "$T_m$ = 77 °C", K.accent, fontsize=10.5, ha="right")
    label(ax2, -50, -17, "koude-denaturatie (−56 °C)", K.accent, fontsize=10)
    label(ax2, 46, 88, "constante $\\Delta H^\\circ$", K.zacht, fontsize=10)
    ax2.set_ylim(-25, 100)
    ax2.set_xlim(-70, 95)
    ax2.set_xlabel("temperatuur (°C)")
    ax2.set_ylabel("$\\Delta G^\\circ$ (kJ/mol)")
    return kader(fig)


def reactie_uitbreiding():
    """Molhoeveelheden tegen de reactie-uitbreiding voor CO + 2 H2 -> CH3OH (1 mol CO, 3 mol H2)."""
    fig, ax = figuur(6.4, 4.4)
    xi = np.linspace(0, 1, 50)
    lijnen = [("CO", 1 - xi, K.rood, (0.06, 1.02)), ("H$_2$", 3 - 2 * xi, K.blauw, (0.55, 2.05)),
              ("CH$_3$OH", xi, K.groen, (0.55, 0.70)), ("totaal", 4 - 2 * xi, K.zacht, (0.55, 3.25))]
    for naam, n, kl, pos in lijnen:
        ax.plot(xi, n, color=kl, lw=2.6 if naam != "totaal" else 1.6,
                ls="-" if naam != "totaal" else (0, (5, 3)))
        label(ax, *pos, naam, kl, fontsize=11)
    ax.axvline(1, color=K.oker, lw=1.2, ls=(0, (4, 3)))
    label(ax, 1.03, 3.6, "$\\xi_\\mathrm{max}$ = 1 mol\n(CO op)", K.oker, fontsize=10.5)
    ax.plot(1, 1, "o", color=K.blauw, ms=6)
    label(ax, 1.03, 1.0, "1 mol H$_2$\nover", K.blauw, fontsize=10, va="center")
    ax.set_xlim(0, 1.27)
    ax.set_ylim(0, 4.2)
    ax.set_xlabel("reactie-uitbreiding $\\xi$ (mol)")
    ax.set_ylabel("hoeveelheid $n_i$ (mol)")
    boven = ax.secondary_xaxis("top")
    boven.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
    boven.set_xticklabels(["0", "0.25", "0.50", "0.75", "1"])
    boven.set_xlabel("omzettingsgraad $X_\\mathrm{CO}$")
    return kader(fig)
