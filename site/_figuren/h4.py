"""Figuren hoofdstuk 4 – Intermoleculaire krachten."""
import numpy as np
from matplotlib.ticker import NullFormatter

from huisstijl import K, figuur, kader, label, achter, pijl, schema  # noqa: F401


def reikwijdte():
    """|V(r)| relatief t.o.v. r = 0.3 nm voor 1/r, 1/r^4 en 1/r^6 (log-log)."""
    fig, ax = figuur(6.6, 4.5)
    r0 = 0.3
    r = np.linspace(0.3, 3.0, 300)
    reeks = [
        (1, "ion–ion  ($1/r$)", K.rood),
        (4, "ion–dipool  ($1/r^4$)", K.oker),
        (6, "Van der Waals  ($1/r^6$)", K.blauw),
    ]
    for n, naam, k in reeks:
        y = (r0 / r) ** n
        ax.loglog(r, y, color=k, lw=2.4)
        label(ax, 3.1, y[-1], naam, k, va="center", fontsize=11)
    ax.axhline(1e-2, color=K.zacht, lw=1, ls=(0, (3, 3)))
    label(ax, 1.25, 1.6e-2, "1 % van de waarde bij contact", K.zacht, fontsize=10)
    ax.set_xlim(0.3, 9)
    ax.set_ylim(2e-7, 1.6)
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.set_xticks([0.3, 0.5, 1, 2, 3])
    ax.set_xticklabels(["0.3", "0.5", "1", "2", "3"])
    ax.set_xlabel("afstand $r$ (nm)")
    ax.set_ylabel(r"$|V(r)|\,/\,|V(0.3\ \mathrm{nm})|$")
    return kader(fig)


def lennard_jones():
    """Lennard-Jones-potentiaal van argon met afstotende en aantrekkende bijdrage."""
    fig, ax = figuur(6.4, 4.2)
    sig, eps = 0.340, 120.0  # nm, K (eps/kB)
    r = np.linspace(0.30, 0.80, 500)
    afst = 4 * eps * (sig / r) ** 12
    aantr = -4 * eps * (sig / r) ** 6
    ax.plot(r, afst, color=K.rood, lw=1.4, ls=(0, (4, 3)))
    ax.plot(r, aantr, color=K.blauw, lw=1.4, ls=(0, (4, 3)))
    ax.plot(r, afst + aantr, color=K.accent, lw=2.6)
    ax.axhline(0, color=K.zacht, lw=0.8)
    req = 2 ** (1 / 6) * sig
    ax.plot([req, req], [-eps, 0], color=K.zacht, lw=1, ls=":")
    ax.annotate("", xy=(req + 0.012, -eps), xytext=(req + 0.012, 0),
                arrowprops=dict(arrowstyle="<->", color=K.oker, lw=1.2))
    label(ax, req + 0.02, -40, "$\\varepsilon/k_B$ = 120 K", K.oker, fontsize=10.5)
    ax.plot(req, -eps, "o", color=K.accent, ms=6)
    label(ax, req - 0.005, -150, "$r_\\mathrm{eq}$ = 0.382 nm", K.accent, fontsize=10.5, ha="center")
    ax.plot(sig, 0, "o", color=K.tekst, ms=5)
    label(ax, sig + 0.006, 18, "$\\sigma$ = 0.340 nm", K.tekst, fontsize=10.5)
    label(ax, 0.42, 230, "afstoting $\\propto 1/r^{12}$", K.rood, fontsize=10.5)
    label(ax, 0.55, -105, "aantrekking $\\propto -1/r^{6}$", K.blauw, fontsize=10.5)
    label(ax, 0.68, -28, "totaal", K.accent, fontsize=11)
    ax.set_xlim(0.30, 0.80)
    ax.set_ylim(-200, 300)
    ax.set_xlabel("afstand $r$ (nm)")
    ax.set_ylabel("$V(r)/k_B$ (K)")
    return kader(fig)


def kookpunt_hydriden():
    """Normaal kookpunt van de hydriden van groep 14-17 (CRC Handbook)."""
    fig, ax = figuur(6.6, 4.6)
    per = [2, 3, 4, 5]
    data = [
        ("groep 14: CH$_4$ … SnH$_4$", [-161.5, -111.9, -88.5, -52.0], K.zacht, ["CH$_4$", "SiH$_4$", "GeH$_4$", "SnH$_4$"]),
        ("groep 15: NH$_3$ … SbH$_3$", [-33.3, -87.7, -62.5, -17.0], K.groen, ["NH$_3$", "PH$_3$", "AsH$_3$", "SbH$_3$"]),
        ("groep 16: H$_2$O … H$_2$Te", [100.0, -60.3, -41.3, -2.0], K.blauw, ["H$_2$O", "H$_2$S", "H$_2$Se", "H$_2$Te"]),
        ("groep 17: HF … HI", [19.5, -85.1, -66.8, -35.4], K.rood, ["HF", "HCl", "HBr", "HI"]),
    ]
    for naam, Tb, k, lab in data:
        ax.plot(per, Tb, "o-", color=k, lw=2, ms=7)
        label(ax, 5.12, Tb[-1], lab[-1], k, va="center", fontsize=10.5)
        label(ax, 1.88, Tb[0], lab[0], k, va="center", ha="right", fontsize=10.5)
    ax.plot([2, 3], [-100, -60.3], color=K.blauw, lw=1.2, ls=":")
    label(ax, 2.05, -112, "verwacht zonder\nwaterstofbruggen", K.blauw, fontsize=10, va="top")
    ax.set_xticks(per)
    ax.set_xticklabels(["2", "3", "4", "5"])
    ax.set_xlim(1.5, 5.6)
    ax.set_ylim(-180, 120)
    ax.set_xlabel("periode van het centrale atoom")
    ax.set_ylabel("normaal kookpunt (°C)")
    return kader(fig)


def kookpunt_alkanen():
    """Kookpunt van n-alkanen C1-C10 en de edelgassen tegen het aantal elektronen (CRC)."""
    fig, ax = figuur(6.6, 4.4)
    n = np.arange(1, 11)
    Tb = [-161.5, -88.6, -42.1, -0.5, 36.1, 68.7, 98.4, 125.6, 150.8, 174.1]
    e = 8 * n + 2  # elektronen in CnH2n+2
    ax.plot(e, Tb, "o-", color=K.accent, lw=2, ms=6)
    for i in [0, 3, 4, 9]:
        label(ax, e[i] - 2, Tb[i] + 9, f"C$_{{{n[i]}}}$", K.accent, ha="right", fontsize=10.5)
    edel = [("He", 2, -268.9), ("Ne", 10, -246.1), ("Ar", 18, -185.8), ("Kr", 36, -153.2), ("Xe", 54, -108.1),
            ("Rn", 86, -61.7)]
    ax.plot([d[1] for d in edel], [d[2] for d in edel], "s-", color=K.oker, lw=2, ms=6)
    for nm, x, y in edel:
        label(ax, x + 2, y - 4, nm, K.oker, va="top", fontsize=10.5)
    label(ax, 68, 85, "n-alkanen", K.accent, fontsize=12)
    label(ax, 62, -150, "edelgassen", K.oker, fontsize=12)
    ax.axhline(20, color=K.zacht, lw=0.8, ls=":")
    label(ax, 88, 26, "kamertemperatuur", K.zacht, fontsize=10, ha="right")
    ax.set_xlim(0, 90)
    ax.set_ylim(-290, 200)
    ax.set_xlabel("aantal elektronen per molecule")
    ax.set_ylabel("normaal kookpunt (°C)")
    return kader(fig)


def trouton():
    """ΔHvap tegen Tb: regel van Trouton (≈ 87 J/(mol K)) en afwijkingen door H-bruggen."""
    fig, ax = figuur(6.4, 4.5)
    data = [("N$_2$", 77.4, 5.6), ("CH$_4$", 111.7, 8.2), ("Ar", 87.3, 6.4), ("CCl$_4$", 349.8, 29.8),
            ("benzeen", 353.2, 30.7), ("CHCl$_3$", 334.3, 29.4), ("hexaan", 341.9, 28.9),
            ("NH$_3$", 239.8, 23.4), ("ethanol", 351.5, 38.6), ("H$_2$O", 373.15, 40.7)]
    T = np.linspace(0, 420, 10)
    ax.fill_between(T, 85 * T / 1000, 88 * T / 1000, color=K.vlak_accent, lw=0)
    ax.plot(T, 87 * T / 1000, color=K.accent, lw=1.5, ls="--")
    label(ax, 175, 8, r"Trouton: $\Delta S_\mathrm{vap} \approx 87$ J mol$^{-1}$ K$^{-1}$", K.accent,
          fontsize=11, rotation=0)
    hb = {"NH$_3$", "ethanol", "H$_2$O"}
    for nm, Tb, dH in data:
        k = K.blauw if nm in hb else K.tekst
        ax.plot(Tb, dH, "o", color=k, ms=7, zorder=5)
        dx, ha = {"hexaan": (0, "center"), "CHCl$_3$": (-8, "right")}.get(nm, (8, "left"))
        dy = {"benzeen": 1.6, "CCl$_4$": -0.4, "hexaan": -2.6, "CHCl$_3$": 0.8}.get(nm, 0)
        label(ax, Tb + dx, dH + dy, nm, k, fontsize=10.5, ha=ha, va="center")
    label(ax, 20, 39, "waterstofbruggen:\nboven de lijn", K.blauw, fontsize=11)
    ax.set_xlim(0, 420)
    ax.set_ylim(0, 46)
    ax.set_xlabel("normaal kookpunt $T_b$ (K)")
    ax.set_ylabel(r"$\Delta H_\mathrm{vap}$ (kJ/mol)")
    return kader(fig)


# ------------------------------------------------------------------ schema's
def _wolk(ax, x, y, rx, ry, kleur, vlak, hoek=0, z=2):
    from matplotlib.patches import Ellipse
    ax.add_patch(Ellipse((x, y), 2 * rx, 2 * ry, angle=hoek, facecolor=vlak, edgecolor=kleur, lw=1.4, zorder=z))


def _dipool(ax, x, y, kleur, vlak, links="−", rechts="+", rx=0.55, ry=0.32):
    _wolk(ax, x, y, rx, ry, kleur, vlak)
    label(ax, x - rx * 0.55, y, f"$\\delta{links}$", kleur, ha="center", va="center", fontsize=11, zorder=5)
    label(ax, x + rx * 0.55, y, f"$\\delta{rechts}$", kleur, ha="center", va="center", fontsize=11, zorder=5)


def im_krachten():
    """Overzicht van de zes soorten krachten tussen moleculen, schematisch."""
    from matplotlib.patches import Circle
    fig, axs = figuur(11.0, 5.0, nrows=2, ncols=3)
    titels = [
        ("ion–ion", r"$V \propto 1/r$"),
        ("ion–dipool", r"$V \propto 1/r^4$"),
        ("dipool–dipool (Keesom)", r"$V \propto 1/(T r^6)$"),
        ("dipool–geïnduceerde dipool (Debye)", r"$V \propto 1/r^6$"),
        ("dispersie (London)", r"$V \propto 1/r^6$"),
        ("waterstofbrug", "gericht, 0.18–0.25 nm"),
    ]
    for ax, (t, f) in zip(axs.flat, titels):
        schema(fig, ax)
        ax.set_xlim(-2.2, 2.2)
        ax.set_ylim(-1.4, 1.3)
        label(ax, 0, 1.12, t, K.accent, ha="center", fontsize=12, fontweight="bold")
        label(ax, 0, -1.3, f, K.tekst, ha="center", fontsize=11.5)
    # (1) ion-ion
    ax = axs[0, 0]
    ax.add_patch(Circle((-0.9, 0), 0.32, facecolor=K.vlak_blauw, edgecolor=K.blauw, lw=1.4))
    ax.add_patch(Circle((0.9, 0), 0.5, facecolor=K.vlak_rood, edgecolor=K.rood, lw=1.4))
    label(ax, -0.9, 0, "Na$^+$", K.blauw, ha="center", va="center", fontsize=11)
    label(ax, 0.9, 0, "Cl$^-$", K.rood, ha="center", va="center", fontsize=11)
    label(ax, 0, -0.75, "volle ladingen", K.zacht, ha="center", fontsize=10.5)
    # (2) ion-dipool: Na+ omringd door watermoleculen, O naar het ion
    ax = axs[0, 1]
    ax.add_patch(Circle((-1.1, 0), 0.32, facecolor=K.vlak_blauw, edgecolor=K.blauw, lw=1.4, zorder=3))
    label(ax, -1.1, 0, "Na$^+$", K.blauw, ha="center", va="center", fontsize=11, zorder=4)
    _dipool(ax, 0.55, 0, K.rood, K.vlak_rood)
    label(ax, 0.55, -0.6, "water: $\\delta-$ (O) naar het ion", K.zacht, ha="center", fontsize=10.5)
    # (3) dipool-dipool
    ax = axs[0, 2]
    _dipool(ax, -0.85, 0, K.rood, K.vlak_rood)
    _dipool(ax, 0.85, 0, K.rood, K.vlak_rood)
    label(ax, 0, -0.65, "kop aan staart: aantrekking", K.zacht, ha="center", fontsize=10.5)
    # (4) dipool - geinduceerde dipool
    ax = axs[1, 0]
    _dipool(ax, -0.85, 0, K.rood, K.vlak_rood)
    _wolk(ax, 0.95, 0, 0.62, 0.36, K.blauw, K.vlak_blauw)
    label(ax, 0.62, 0, "$\\delta-$", K.blauw, ha="center", va="center", fontsize=11)
    label(ax, 1.28, 0, "$\\delta+$", K.blauw, ha="center", va="center", fontsize=11)
    label(ax, 0, -0.68, "polair + apolair (vervormde wolk)", K.zacht, ha="center", fontsize=10.5)
    # (5) dispersie
    ax = axs[1, 1]
    for x in (-0.85, 0.85):
        _wolk(ax, x, 0, 0.55, 0.42, K.blauw, K.vlak_blauw)
        ax.add_patch(Circle((x + 0.12, 0.2), 0.06, facecolor=K.tekst, edgecolor="none", zorder=4))
        label(ax, x - 0.28, 0, "$\\delta-$", K.blauw, ha="center", va="center", fontsize=10.5, zorder=5)
        label(ax, x + 0.3, -0.05, "$\\delta+$", K.blauw, ha="center", va="center", fontsize=10.5, zorder=5)
    label(ax, 0, -0.75, "kortstondige dipolen, in de pas", K.zacht, ha="center", fontsize=10.5)
    # (6) waterstofbrug O-H...O
    ax = axs[1, 2]
    ax.add_patch(Circle((-1.25, 0), 0.3, facecolor=K.vlak_rood, edgecolor=K.rood, lw=1.4, zorder=3))
    ax.add_patch(Circle((-0.45, 0), 0.17, facecolor=K.vlak_grijs, edgecolor=K.tekst, lw=1.2, zorder=3))
    ax.add_patch(Circle((0.85, 0), 0.3, facecolor=K.vlak_rood, edgecolor=K.rood, lw=1.4, zorder=3))
    ax.plot([-0.95, -0.62], [0, 0], color=K.tekst, lw=2.2, zorder=2)
    ax.plot([-0.27, 0.42], [0, 0], color=K.blauw, lw=2, ls=(0, (2, 2)), zorder=2)
    label(ax, -1.25, 0, "O", K.rood, ha="center", va="center", fontsize=11, zorder=4)
    label(ax, -0.45, 0, "H", K.tekst, ha="center", va="center", fontsize=10, zorder=4)
    label(ax, 0.85, 0, "O", K.rood, ha="center", va="center", fontsize=11, zorder=4)
    for dy in (-0.09, 0.09):
        ax.plot(0.47, dy, "o", color=K.rood, ms=3.2, zorder=4)
    label(ax, 0.1, 0.22, "H-brug", K.blauw, ha="center", fontsize=10.5)
    label(ax, 0, -0.7, "H op N, O of F + vrij elektronenpaar", K.zacht, ha="center", fontsize=10.5)
    return kader(fig)


def _druppel(ax, x0, theta_deg, V=1.0, kleur=None, vlak=None):
    """Bolkap met contacthoek theta en (ongeveer) gelijk volume."""
    th = np.radians(theta_deg)
    # volume bolkap per R^3: pi/3 (2 - 3cos + cos^3)
    R = (V / (np.pi / 3 * (2 - 3 * np.cos(th) + np.cos(th) ** 3))) ** (1 / 3)
    yc = -R * np.cos(th)
    phi = np.linspace(-np.pi / 2 - th, -np.pi / 2 + th, 200) + np.pi
    x = x0 + R * np.cos(phi)
    y = yc + R * np.sin(phi)
    y = np.where(y < 0, 0, y)
    ax.fill(x, y, color=vlak, zorder=2)
    ax.plot(x, y, color=kleur, lw=1.8, zorder=3)
    return R, yc


def bevochtiging():
    """Waterdruppels op glas, polyetheen en teflon: contacthoek en oppervlakte-energie."""
    from matplotlib.patches import Arc, Rectangle
    fig, ax = figuur(10.0, 3.6)
    schema(fig, ax)
    ax.set_xlim(-0.2, 12.2)
    ax.set_ylim(-1.25, 2.4)
    gevallen = [(2.0, 20, "schoon glas", "> 100 mJ/m²", "bevochtigt"),
                (6.0, 95, "polyetheen (PE)", "31 mJ/m²", "parelt"),
                (10.0, 110, "teflon (PTFE)", "19 mJ/m²", "parelt sterk")]
    for x0, th, naam, e, woord in gevallen:
        ax.add_patch(Rectangle((x0 - 1.9, -0.35), 3.8, 0.35, facecolor=K.vlak_grijs, edgecolor=K.zacht, lw=1))
        R, yc = _druppel(ax, x0, th, V=1.2, kleur=K.blauw, vlak=K.vlak_blauw)
        a = R * np.sin(np.radians(th))
        # raaklijn in het rechter contactpunt
        t = np.radians(th)
        L = 0.75
        ax.plot([x0 + a, x0 + a - L * np.cos(t)], [0, L * np.sin(t)], color=K.oker, lw=1.4, zorder=4)
        ax.add_patch(Arc((x0 + a, 0), 0.7, 0.7, theta1=180 - th, theta2=180, color=K.oker, lw=1.3, zorder=4))
        label(ax, x0 + a + 0.15, 0.42 if th > 60 else 0.18, f"{th}°", K.oker, fontsize=11)
        label(ax, x0, -0.6, naam, K.tekst, ha="center", va="top", fontsize=11.5, fontweight="bold")
        label(ax, x0, -0.95, f"oppervlakte-energie {e}", K.zacht, ha="center", va="top", fontsize=10.5)
        label(ax, x0, 2.15, woord, K.blauw, ha="center", fontsize=11)
    return kader(fig)


def hechting():
    """(a) Droog contact enkel op toppen; (b) vloeibare lijm vult de ruwheid; (c) F/A tegen afstand D."""
    from matplotlib.ticker import NullFormatter
    fig, (a1, a2) = figuur(11.0, 4.6, ncols=2, gridspec_kw=dict(width_ratios=[1.05, 1]))
    schema(fig, a1)
    a1.set_xlim(0, 10)
    a1.set_ylim(-0.2, 7.4)
    rng = np.random.default_rng(7)
    x = np.linspace(0, 10, 400)

    def profiel(seed):
        r = np.random.default_rng(seed)
        y = np.zeros_like(x)
        for k in range(1, 9):
            y += r.normal(0, 0.28 / k ** 0.7) * np.sin(k * 1.3 * x + r.uniform(0, 6))
        return y

    for y0, titel, lijm in [(4.0, "(a) zonder lijm: contact op enkele toppen", False),
                            (0.2, "(b) met vloeibare lijm: overal contact", True)]:
        onder = profiel(1) * 0.9
        boven = profiel(2) * 0.9
        # schuif boven zo dat de toppen net raken
        gap = 1.35 + boven - onder
        verschuif = gap.min()
        b = 1.35 + boven - verschuif  # bovenste oppervlak raakt onder in 1 punt
        a1.fill_between(x, y0, y0 + 0.6 + onder, color=K.vlak_grijs, lw=0)
        a1.plot(x, y0 + 0.6 + onder, color=K.zacht, lw=1.3)
        a1.fill_between(x, y0 + 0.6 + b, y0 + 2.6, color=K.vlak_accent, lw=0)
        a1.plot(x, y0 + 0.6 + b, color=K.accent, lw=1.3)
        if lijm:
            a1.fill_between(x, y0 + 0.6 + onder, y0 + 0.6 + b, color=K.vlak_oker, lw=0)
            a1.plot(x, y0 + 0.6 + onder + 0 * x, color=K.oker, lw=0.0)
            label(a1, 9.9, y0 + 1.45, "lijm", K.oker, ha="right", fontsize=10.5, bbox=achter())
        else:
            i = np.argmin(b - onder)
            a1.plot(x[i], y0 + 0.6 + onder[i], "o", color=K.rood, ms=6, zorder=5)
            label(a1, x[i], y0 + 2.85, "contact", K.rood, ha="center", fontsize=10.5)
            pijl(a1, (x[i], y0 + 2.8), (x[i], y0 + 0.75 + onder[i] + 0.4), K.rood, lw=1.2)
        label(a1, 0.05, y0 + 2.85 if lijm else y0 + 3.2, titel, K.tekst, fontsize=11)

    D = np.logspace(np.log10(0.3), 2, 200)  # nm
    AH = 1e-19
    FA = AH / (6 * np.pi * (D * 1e-9) ** 3) / 1e5  # bar
    a2.loglog(D, FA, color=K.accent, lw=2.4)
    for d, t, dx in [(0.4, "0.4 nm: 800 bar", 1.25), (40, "40 nm: 0.0008 bar", 1.25)]:
        f = AH / (6 * np.pi * (d * 1e-9) ** 3) / 1e5
        a2.plot(d, f, "o", color=K.oker, ms=7, zorder=5)
        label(a2, d * dx, f * 1.6, t, K.oker, fontsize=10.5)
    a2.axhline(1, color=K.zacht, lw=0.9, ls=(0, (3, 3)))
    label(a2, 0.33, 1.6, "1 bar", K.zacht, fontsize=10)
    a2.set_xlim(0.3, 100)
    a2.set_ylim(1e-5, 5e3)
    a2.xaxis.set_minor_formatter(NullFormatter())
    a2.set_xticks([0.3, 1, 3, 10, 30, 100])
    a2.set_xticklabels(["0.3", "1", "3", "10", "30", "100"])
    a2.set_xlabel("afstand $D$ tussen de oppervlakken (nm)")
    a2.set_ylabel("aantrekking $F/A$ (bar)")
    a2.set_title("(c) Van der Waals tussen twee vlakken", fontsize=11.5, color=K.tekst, loc="left")
    return kader(fig)
