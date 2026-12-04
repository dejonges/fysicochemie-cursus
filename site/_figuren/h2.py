"""Figuren hoofdstuk 2 – De moleculaire oorsprong van chemische energie."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from matplotlib.patches import Circle, FancyArrowPatch

from huisstijl import K, figuur, kader, label, pijl, achter, schema, toon  # noqa: F401

h = 6.62607015e-34
c = 2.99792458e8
kB = 1.380649e-23
NA = 6.02214076e23
eV = 1.602176634e-19


def _golflengte_kleur(nm):
    """Benaderende RGB-kleur van zichtbaar licht (380-750 nm)."""
    w = nm
    if 380 <= w < 440:
        r, g, b = -(w - 440) / 60, 0.0, 1.0
    elif w < 490:
        r, g, b = 0.0, (w - 440) / 50, 1.0
    elif w < 510:
        r, g, b = 0.0, 1.0, -(w - 510) / 20
    elif w < 580:
        r, g, b = (w - 510) / 70, 1.0, 0.0
    elif w < 645:
        r, g, b = 1.0, -(w - 645) / 65, 0.0
    elif w <= 750:
        r, g, b = 1.0, 0.0, 0.0
    else:
        r, g, b = 0.5, 0.5, 0.5
    f = 0.35 + 0.65 * (min(w - 380, 750 - w, 40) / 40) if 380 <= w <= 750 else 1
    return (r * f, g * f, b * f)


def _regenboog(ax, x0, x1, y0, y1, alfa=1.0, n=200):
    lam = np.linspace(380, 750, n)
    img = np.array([[_golflengte_kleur(l) for l in lam]])
    ax.imshow(img, extent=(x0, x1, y0, y1), aspect="auto", alpha=alfa, zorder=0)


# ------------------------------------------------------- ultravioletcatastrofe
def uv_catastrofe():
    fig, ax = figuur(6.8, 4.5)
    lam = np.linspace(30, 3000, 800) * 1e-9

    def planck(T):
        return 2 * h * c**2 / lam**5 / np.expm1(h * c / (lam * kB * T))

    norm = planck(5000).max()  # maximum bij 5000 K = 1
    rj = 2 * c * kB * 5000 / lam**4 / norm
    _regenboog(ax, 380, 750, 0, 0.035, alfa=0.85)
    label(ax, 565, 0.055, "zichtbaar", K.zacht, ha="center", fontsize=10)
    for T, k in [(3000, K.rood), (4000, K.oker), (5000, K.blauw)]:
        B = planck(T) / norm
        ax.plot(lam * 1e9, B, color=k)
        i = np.argmax(B)
        label(ax, lam[i] * 1e9 + 60, B[i] + 0.025, f"{T} K", k, fontsize=11)
    ax.plot(lam * 1e9, rj, color=K.tekst, lw=2.2)
    label(ax, 1480, 1.0, "klassieke theorie\n(Rayleigh-Jeans, 5000 K)", K.tekst, fontsize=11)
    label(ax, 2950, 0.73, "wet van Planck", K.blauw, ha="right", fontsize=11)
    pijl(ax, (2280, 0.705), (900, 0.476), K.blauw, lw=1.2)
    ax.set_xlim(0, 3000)
    ax.set_ylim(0, 1.2)
    ax.set_xlabel(r"golflengte $\lambda$ (nm)")
    ax.set_ylabel("uitgestraalde intensiteit\n(relatief, maximum bij 5000 K = 1)")
    return kader(fig)


# ----------------------------------------------------------- foto-elektrisch effect
def foto_elektrisch():
    fig, ax = figuur(6.4, 4.3)
    schema(fig, ax)
    ax.set_aspect("auto")
    Phi, Ek = 4.0, 2.6
    ax.fill_between([1.4, 8.2], Phi, Phi + Ek + 0.9, color=K.vlak_accent, lw=0, zorder=0)
    for y, t in [(0, "gebonden elektron in het metaal"), (Phi, "vrij elektron in rust"),
                 (Phi + Ek, "uitgestoten foto-elektron")]:
        ax.plot([1.4, 8.2], [y, y], color=K.as_, lw=1.8)
        label(ax, 8.4, y, t, K.tekst, va="center", fontsize=11.5)
    label(ax, 6.0, Phi + Ek + 0.5, "vrije elektronen", K.accent, ha="center", fontsize=10.5, style="italic")
    # foton
    x = 2.6
    pijl(ax, (x, 0), (x, Phi + Ek), K.paars, lw=2.2)
    label(ax, x - 0.25, (Phi + Ek) / 2, r"$h\nu$", K.paars, ha="right", va="center", fontsize=15)
    x = 4.2
    pijl(ax, (x, 0), (x, Phi), K.oker, lw=2.2)
    label(ax, x + 0.2, Phi / 2, r"$\Phi$" + "\nwerkfunctie", K.oker, va="center", fontsize=12)
    pijl(ax, (x, Phi), (x, Phi + Ek), K.groen, lw=2.2)
    label(ax, x + 0.2, Phi + Ek / 2, r"$E_k$" + "\nkinetische energie", K.groen, va="center", fontsize=12)
    # energie-as
    pijl(ax, (0.7, -0.3), (0.7, 7.6), K.as_, lw=1.4)
    label(ax, 0.45, 3.6, "energie $E$", K.tekst, rotation=90, ha="center", va="center")
    ax.set_xlim(0.2, 13.4)
    ax.set_ylim(-0.6, 7.9)
    return kader(fig)


# ------------------------------------------------------------------ model van Bohr
def bohr():
    fig, ax = figuur(5.6, 4.6)
    schema(fig, ax)
    for n, r in [(1, 1.0), (2, 2.0), (3, 3.0)]:
        ax.add_patch(Circle((0, 0), r, fill=False, ec=K.zacht, lw=1.4, ls=(0, (3, 3))))
        label(ax, -0.15, r + 0.12, f"$n$ = {n}", K.accent, ha="right", fontsize=12)
    ax.add_patch(Circle((0, 0), 0.22, color=K.rood, zorder=3))
    label(ax, 0.3, -0.45, "+$Ze$", K.rood, fontsize=13)
    a3, a2 = np.radians(35), np.radians(18)
    p3 = (3 * np.cos(a3), 3 * np.sin(a3))
    p2 = (2 * np.cos(a2), 2 * np.sin(a2))
    for p in (p3, p2):
        ax.add_patch(Circle(p, 0.13, color=K.blauw, zorder=4))
    ax.add_patch(FancyArrowPatch(p3, p2, arrowstyle="-|>", mutation_scale=14, color=K.blauw, lw=1.8,
                                 shrinkA=6, shrinkB=6, connectionstyle="arc3,rad=0.25", zorder=5))
    label(ax, 2.72, 2.05, "elektron valt\nnaar lager niveau", K.blauw, fontsize=10.5, ha="left")
    # foton als golfje
    x = np.linspace(0, 1.8, 200)
    y = 0.16 * np.sin(2 * np.pi * x / 0.3)
    x0, y0 = 2.35, 0.55
    ax.plot(x0 + x, y0 + y, color=K.oker, lw=2)
    pijl(ax, (x0 + 1.75, y0), (x0 + 2.15, y0), K.oker, lw=2)
    label(ax, x0 + 1.3, y0 + 0.3, "foton wordt\nuitgezonden", K.oker, ha="center", va="bottom", fontsize=10.5)
    label(ax, x0 + 1.1, y0 - 0.85, r"$\Delta E = h\nu$", K.oker, ha="center", fontsize=14)
    ax.set_xlim(-3.3, 4.7)
    ax.set_ylim(-3.3, 3.5)
    return kader(fig)


# ---------------------------------------------------------------------- orbitalen
def _Y(naam, th, ph):
    st, ct = np.sin(th), np.cos(th)
    return {
        "s": np.ones_like(th),
        "p_z": ct, "p_x": st * np.cos(ph), "p_y": st * np.sin(ph),
        "d_{z^2}": 3 * ct**2 - 1, "d_{xz}": st * ct * np.cos(ph), "d_{yz}": st * ct * np.sin(ph),
        "d_{xy}": st**2 * np.sin(2 * ph), "d_{x^2-y^2}": st**2 * np.cos(2 * ph),
    }[naam]


def orbitalen():
    rijen = [["s"], ["p_x", "p_y", "p_z"], ["d_{xy}", "d_{xz}", "d_{yz}", "d_{x^2-y^2}", "d_{z^2}"]]
    fig = plt.figure(figsize=(8.4, 5.6))
    fig.get_layout_engine().set(w_pad=0.05, h_pad=0.05)
    gs = fig.add_gridspec(3, 10)
    th, ph = np.meshgrid(np.linspace(0, np.pi, 70), np.linspace(0, 2 * np.pi, 110))
    plus, min_ = np.array(to_rgb(K.accent)), np.array(to_rgb(K.oker))
    for i, rij in enumerate(rijen):
        n = len(rij)
        start = 5 - n
        for j, naam in enumerate(rij):
            ax = fig.add_subplot(gs[i, start + 2 * j:start + 2 * j + 2], projection="3d")
            Y = _Y(naam, th, ph)
            r = np.abs(Y) / np.abs(Y).max()
            X, Yc, Z = r * np.sin(th) * np.cos(ph), r * np.sin(th) * np.sin(ph), r * np.cos(th)
            basis = np.where((Y >= 0)[..., None], plus, min_)
            # eenvoudige belichting op basis van de normaal ~ positie
            nrm = np.stack([X, Yc, Z], -1)
            nrm /= np.linalg.norm(nrm, axis=-1, keepdims=True) + 1e-9
            lv = np.array([-0.5, -0.6, 0.8]); lv /= np.linalg.norm(lv)
            hel = 0.55 + 0.45 * np.clip(nrm @ lv, 0, 1)
            kleur = np.clip(basis * hel[..., None] + 0.12 * (1 - hel[..., None]), 0, 1)
            ax.plot_surface(X, Yc, Z, facecolors=kleur, rstride=1, cstride=1, linewidth=0,
                            antialiased=False, shade=False, rasterized=True)
            ax.set_box_aspect((1, 1, 1))
            lim = 0.75
            ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_zlim(-lim, lim)
            ax.view_init(elev=22, azim=35)
            ax.set_axis_off()
            ax.patch.set_alpha(0)
            ax.text2D(0.5, -0.02, f"${naam}$", transform=ax.transAxes, ha="center",
                      color=K.tekst, fontsize=12)
    fig.text(0.04, 0.84, "$\\ell = 0$", color=K.zacht, fontsize=12)
    fig.text(0.04, 0.51, "$\\ell = 1$", color=K.zacht, fontsize=12)
    fig.text(0.04, 0.18, "$\\ell = 2$", color=K.zacht, fontsize=12)
    fig.text(0.97, 0.84, "■ positief", color=K.accent, ha="right", fontsize=11)
    fig.text(0.97, 0.78, "■ negatief", color=K.oker, ha="right", fontsize=11)
    fig.text(0.97, 0.72, "teken van de golffunctie", color=K.zacht, ha="right", fontsize=10)
    return kader(fig)


# ------------------------------------------------------- waterstofspectrum + overgangen
SERIES = [(1, "Lyman"), (2, "Balmer"), (3, "Paschen")]


def waterstof():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.4, 6.6), height_ratios=[1, 3.1])
    fig.get_layout_engine().set(w_pad=0.18, h_pad=0.12)
    kl = {1: K.paars, 2: K.accent, 3: K.rood}
    RH = 1.0967758e7  # m-1

    # bovenaan: lijnenspectrum (logaritmische golflengte-as)
    a1.set_xscale("log")
    a1.axvspan(380, 750, color=K.vlak_grijs, lw=0, zorder=0)
    for nl, naam in SERIES:
        lams = [1e9 / (RH * (1 / nl**2 - 1 / nh**2)) for nh in range(nl + 1, nl + 9)]
        for l in lams:
            kleur = _golflengte_kleur(l) if 380 <= l <= 750 else kl[nl]
            a1.plot([l, l], [0, 1], color=kleur, lw=1.8)
        a1.text(np.sqrt(min(lams) * max(lams)), 1.12, naam, color=kl[nl], ha="center", fontsize=11.5)
    a1.set_xlim(85, 2000)
    a1.set_ylim(0, 1.5)
    a1.set_yticks([])
    a1.spines["left"].set_visible(False)
    a1.set_xticks([100, 200, 500, 1000, 2000], ["100", "200", "500", "1000", "2000"])
    a1.set_xlabel(r"golflengte $\lambda$ (nm)", labelpad=2)

    # onderaan: energieniveaus en overgangen
    E = lambda n: -13.6057 / n**2
    for n in range(1, 7):
        a2.plot([0, 10], [E(n), E(n)], color=K.as_, lw=1.4)
        if n <= 4:
            a2.text(-0.2, E(n), f"$n$ = {n}", ha="right", va="center", fontsize=10.5, color=K.tekst)
        if n <= 3:
            a2.text(10.2, E(n), f"{E(n):.2f} eV", va="center", fontsize=10.5, color=K.zacht)
    a2.plot([0, 10], [0, 0], color=K.as_, lw=1.4, ls=(0, (4, 3)))
    a2.text(-0.2, 0, r"$n = \infty$", ha="right", va="center", fontsize=10.5)
    a2.text(10.2, 0, "0 eV (geïoniseerd)", va="center", fontsize=10.5, color=K.zacht)
    x0 = {1: 0.6, 2: 4.6, 3: 7.7}
    for nl, naam in SERIES:
        for i, nh in enumerate(range(nl + 1, 7)):
            x = x0[nl] + 0.42 * i
            a2.annotate("", xy=(x, E(nl)), xytext=(x, E(nh)),
                        arrowprops=dict(arrowstyle="-|>", color=kl[nl], lw=1.6, shrinkA=0, shrinkB=0,
                                        mutation_scale=11))
        tekst = f"{naam} (naar $n$ = {nl})" if nl == 3 else f"{naam}\n(naar $n$ = {nl})"
        a2.text(x0[nl] + 0.21 * (6 - nl - 1), E(nl) - 0.45, tekst,
                color=kl[nl], ha="center", va="top", fontsize=10.5 if nl == 3 else 11)
    a2.set_xlim(-1.6, 13.2)
    a2.set_ylim(-15.4, 0.8)
    a2.set_xticks([])
    a2.spines["bottom"].set_visible(False)
    a2.set_ylabel("energie $E_n$ (eV)")
    return kader(fig)


# ---------------------------------------------------------------- molecuulorbitalen
def molecuulorbitalen():
    fig, assen = plt.subplots(1, 2, figsize=(8.4, 4.4))
    for ax, (titel, n_el, orde) in zip(assen, [(r"H$_2$", 2, "1"), (r"He$_2$", 4, "0")]):
        schema(fig, ax)
        ax.set_aspect("auto")
        yA, yb, ya = 0.0, -1.3, 1.6
        for xs, y in [((0, 1.1), yA), ((3.9, 5.0), yA), ((1.95, 3.05), yb), ((1.95, 3.05), ya)]:
            ax.plot(xs, [y, y], color=K.tekst, lw=2.4, solid_capstyle="butt")
        for x1, x2, y in [(1.1, 1.95, yb), (1.1, 1.95, ya), (3.9, 3.05, yb), (3.9, 3.05, ya)]:
            ax.plot([x1, x2], [yA, y], color=K.zacht, lw=1.1, ls=(0, (3, 3)))
        label(ax, 2.5, yb - 0.62, r"$\sigma_{1s}$  bindend", K.accent, ha="center")
        label(ax, 2.5, ya + 0.45, r"$\sigma^*_{1s}$  antibindend", K.rood, ha="center")

        def elektronen(xm, y, n):
            dx = 0.14
            for i in range(n):
                x = xm - dx if i == 0 else xm + dx
                y0, y1 = (y - 0.32, y + 0.32) if i == 0 else (y + 0.32, y - 0.32)
                ax.annotate("", xy=(x, y1), xytext=(x, y0),
                            arrowprops=dict(arrowstyle="-|>", color=K.blauw, lw=1.6, mutation_scale=11,
                                            shrinkA=0, shrinkB=0))

        per_atoom = n_el // 2
        elektronen(0.55, yA, per_atoom)
        elektronen(4.45, yA, per_atoom)
        elektronen(2.5, yb, 2)
        if n_el > 2:
            elektronen(2.5, ya, 2)
        label(ax, 2.5, 2.55, titel, K.tekst, ha="center", fontsize=15)
        label(ax, 0.55, -0.8, "1$s$\natoom A", K.zacht, ha="center", fontsize=10.5)
        label(ax, 4.45, -0.8, "1$s$\natoom B", K.zacht, ha="center", fontsize=10.5)
        label(ax, 2.5, -2.55, f"bindingsorde = {orde}", K.paars, ha="center", fontsize=12,
              bbox=dict(boxstyle="round,pad=0.35", fc=K.vlak_paars, ec="none"))
        ax.set_xlim(-0.6, 5.6)
        ax.set_ylim(-3.0, 2.9)
    ax = assen[0]
    pijl(ax, (-0.45, -2.2), (-0.45, 2.3), K.as_, lw=1.3)
    label(ax, -0.62, 0, "energie", K.tekst, rotation=90, ha="center", va="center", fontsize=11)
    return kader(fig)


# ================================================================ VOORSTELLEN
def ek_frequentie():
    """Kinetische energie van foto-elektronen vs. frequentie voor twee metalen."""
    fig, ax = figuur(6.8, 4.5)
    nu = np.linspace(0, 16, 300)  # 1e14 Hz
    hE = h * 1e14 / eV  # eV per 1e14 Hz
    ax.axvspan(4.0, 7.9, color=K.vlak_grijs, lw=0, zorder=0)
    _regenboog(ax, 4.0, 7.9, -0.25, -0.05)
    label(ax, 5.95, 4.55, "zichtbaar licht", K.zacht, ha="center", fontsize=10.5)
    for naam, Phi, k in [("natrium", 2.30, K.accent), ("koper", 4.70, K.rood)]:
        nu0 = Phi / hE
        m = nu >= nu0
        ax.plot(nu[m], hE * nu[m] - Phi, color=k)
        ax.plot(nu[~m], 0 * nu[~m], color=k, lw=2.6, alpha=0.35)
        ax.plot(nu0, 0, "o", color=k, zorder=5)
        label(ax, nu0, -0.55, rf"$\nu_0$ = {nu0:.1f}", k, ha="center", fontsize=10.5)
        label(ax, 15.8, hE * 15.8 - Phi + 0.12, f"{naam}\n$\\Phi$ = {Phi:.2f} eV", k,
              ha="right", va="bottom", fontsize=11)
    label(ax, 9.6, 1.2, r"helling = $h$" + "\n(voor elk metaal dezelfde)", K.tekst, fontsize=11)
    label(ax, 0.3, 3.3, "onder de drempel $\\nu_0$:\ngeen elektronen,\nhoe fel het licht ook is",
          K.zacht, fontsize=10.5, style="italic")
    ax.set_xlim(0, 16)
    ax.set_ylim(-0.8, 5)
    ax.axhline(0, color=K.as_, lw=0.8)
    ax.set_xlabel(r"frequentie van het licht $\nu$ ($10^{14}$ Hz)")
    ax.set_ylabel(r"kinetische energie $E_k$ (eV)")
    return kader(fig)


def spectrum_bindingen():
    """Energie van een mol fotonen over het spectrum, vergeleken met bindingsenergieën."""
    fig, ax = figuur(7.6, 4.9)
    lam = np.geomspace(50, 1e9, 400)  # nm
    E = h * c / (lam * 1e-9) * NA / 1000  # kJ/mol
    gebieden = [(50, 380, "UV", K.vlak_paars), (750, 1e6, "infrarood", K.vlak_rood),
                (1e6, 1e9, "microgolf", K.vlak_oker)]
    for a, b, t, k in gebieden:
        ax.axvspan(a, b, color=k, lw=0, zorder=0)
        label(ax, np.sqrt(a * b), 15000, t, K.zacht, ha="center", va="top", fontsize=10.5)
    _regenboog(ax, 380, 750, 1e-4, 3e4, alfa=0.35)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.plot(lam, E, color=K.tekst, lw=2.6, zorder=4)
    for t, e, va, x in [("N≡N  945", 945, "bottom", 3e5), ("O–H  463", 463, "bottom", 3e7),
                        ("C–C  348", 348, "top", 3e6)]:
        ax.axhline(e, color=K.accent, lw=1.1, ls=(0, (4, 3)), zorder=2)
        label(ax, x, e * (1.08 if va == "bottom" else 0.92), t, K.accent, ha="center", va=va, fontsize=10.5)
    RT = 8.314e-3 * 298
    ax.axhline(RT, color=K.rood, lw=1.1, ls=(0, (4, 3)))
    label(ax, 8e8, RT * 1.12, r"$RT$ bij 25 °C = 2.5", K.rood, ha="right", va="bottom", fontsize=10.5)
    ax.plot(1.22e8, h * c / 0.122 * NA / 1000, "o", color=K.oker, zorder=5)
    label(ax, 1.22e8, h * c / 0.122 * NA / 1000 * 2.2, "magnetron\n(12 cm)", K.oker, ha="center",
          va="bottom", fontsize=10)
    label(ax, 900, 0.3, "← UV breekt C–C-bindingen:\n    zonnebrand, vergeelde kunststof", K.paars,
          fontsize=10.5, va="center")
    label(ax, 4e4, 110, "IR en microgolven:\nmoleculen trillen en\ndraaien sneller (opwarmen),\nbindingen blijven heel",
          K.rood, fontsize=10.5, va="top")
    ax.set_xlim(50, 1e9)
    ax.set_ylim(1e-4, 30000)
    ax.set_xlabel(r"golflengte $\lambda$ (nm)")
    ax.set_ylabel("energie per mol fotonen (kJ mol$^{-1}$)")
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: f"{v:g}"))
    return kader(fig)


def morse_h2():
    """Potentiële energie van H2 in functie van de kernafstand (Morse) met trillingsniveaus."""
    fig, ax = figuur(6.8, 4.6)
    De, re, a = 458.0, 74.1, 0.01935  # kJ/mol, pm, 1/pm
    r = np.linspace(38, 330, 600)
    V = De * (1 - np.exp(-a * (r - re))) ** 2 - De
    ax.plot(r, V, color=K.accent, zorder=4)
    we = 52.6  # kJ/mol (4401 cm-1)
    for v in range(6):
        Ev = we * (v + 0.5) - we**2 * (v + 0.5) ** 2 / (4 * De) - De
        r1 = re - np.log(1 + np.sqrt((Ev + De) / De)) / a
        r2 = re - np.log(1 - np.sqrt((Ev + De) / De)) / a
        ax.plot([r1, r2], [Ev, Ev], color=K.blauw, lw=1.3, zorder=3)
    E0 = we * 0.5 - we**2 * 0.25 / (4 * De) - De
    ax.axhline(0, color=K.zacht, lw=1.1, ls=(0, (4, 3)))
    label(ax, 325, 12, "twee losse H-atomen", K.zacht, ha="right", fontsize=10.5)
    ax.plot([re, re], [-De, 40], color=K.zacht, lw=1.0, ls=(0, (1.5, 2.5)))
    label(ax, re + 3, 55, r"$r_e$ = 74 pm" + "\nbindingslengte", K.tekst, fontsize=10.5)
    pijl(ax, (305, 0), (305, -De), K.rood, lw=1.4, stijl="<|-|>")
    label(ax, 298, -380, r"$D_e$ = 458 kJ mol$^{-1}$", K.rood, ha="right", va="center", fontsize=11)
    pijl(ax, (180, 0), (180, E0), K.oker, lw=1.4, stijl="<|-|>")
    label(ax, 185, -235, r"$D_0$ = 432 kJ mol$^{-1}$" + "\n(nodig om te breken)", K.oker,
          va="center", fontsize=10.5)
    label(ax, 128, -330, "trillingsniveaus", K.blauw, fontsize=10.5)
    label(ax, 44, 260, "kernen te dicht:\nsterke afstoting", K.tekst, fontsize=10.5)
    ax.set_xlim(30, 330)
    ax.set_ylim(-500, 330)
    ax.set_xlabel("afstand tussen de kernen $r$ (pm)")
    ax.set_ylabel(r"potentiële energie (kJ mol$^{-1}$)")
    return kader(fig)


# ================================================================ CASE: CO2 EN HET BROEIKASEFFECT
_C2 = h * c / kB * 100  # tweede stralingsconstante in cm K


def _planck(lam_um, T):
    """Wet van Planck: uitgestraald vermogen per golflengte-eenheid (willekeurige eenheid)."""
    lam = lam_um * 1e-6
    x = h * c / (lam * kB * T)
    with np.errstate(over="ignore"):
        return lam**-5 / np.expm1(x)


def zon_aarde_spectrum():
    """Straling van de zon (5800 K) en van de aarde (15 °C), met de absorptiebanden van CO2."""
    fig, ax = figuur(7.4, 4.6)
    lam = np.geomspace(0.1, 100, 800)
    for T, naam, k, x, y in [(5772, "zon\n(5800 K)", K.oker, 0.27, 0.80),
                             (288, "aarde\n(15 °C)", K.rood, 32, 0.80)]:
        B = _planck(lam, T)
        B = B / B.max()
        ax.fill_between(lam, B, color=k, alpha=0.18, lw=0)
        ax.plot(lam, B, color=k)
        label(ax, x, y, naam, k, ha="center", fontsize=11.5)
        lmax = 2897.8 / T
        ax.plot([lmax, lmax], [0, 1.0], color=k, lw=1.0, ls=(0, (2, 2)))
        label(ax, lmax, 1.03, rf"$\lambda_{{\max}}$ = {lmax:.1f} µm" if lmax > 1 else
              rf"$\lambda_{{\max}}$ = {lmax:.2f} µm", k, ha="center", va="bottom", fontsize=10.5)
    _regenboog(ax, 0.38, 0.75, -0.075, -0.02)
    for a, b, t in [(4.2, 4.45, "4.3 µm"), (13.5, 17.0, "15 µm")]:
        ax.axvspan(a, b, color=K.accent, alpha=0.28, lw=0, zorder=1)
        label(ax, np.sqrt(a * b), 1.20, t, K.accent, ha="center", va="bottom", fontsize=10.5)
    label(ax, 8.0, 1.36, r"absorptie door CO$_2$", K.accent, ha="center", va="bottom", fontsize=11)
    ax.set_xscale("log")
    ax.set_xlim(0.1, 100)
    ax.set_ylim(-0.09, 1.5)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: f"{v:g}"))
    ax.set_xlabel(r"golflengte $\lambda$ (µm)")
    ax.set_ylabel("uitgestraald vermogen\n(elk geschaald op zijn maximum)")
    return kader(fig)


def ndir_sensor():
    """Principe van een CO2-meter: infrarood licht door een gascel, filter bij 4.26 µm, detector."""
    fig, ax = figuur(7.6, 2.9)
    schema(fig, ax)
    # lamp
    ax.add_patch(Circle((0.6, 1.0), 0.35, fc=K.vlak_rood, ec=K.rood, lw=1.6))
    label(ax, 0.6, 0.35, "IR-lamp", K.rood, ha="center", va="top", fontsize=10.5)
    # gascel
    ax.add_patch(plt.Rectangle((1.5, 0.45), 4.0, 1.1, fc=K.vlak_accent, ec=K.accent, lw=1.6))
    label(ax, 3.5, 0.35, "gascel met lucht uit de klas", K.accent, ha="center", va="top", fontsize=10.5)
    rng = np.random.default_rng(3)
    for x, y in zip(rng.uniform(1.75, 5.25, 26), rng.uniform(0.6, 1.4, 26)):
        ax.add_patch(Circle((x, y), 0.035, fc=K.zacht, ec="none"))
    for x, y in [(2.3, 1.22), (3.3, 0.72), (4.4, 1.15)]:
        ax.add_patch(Circle((x, y), 0.05, fc=K.tekst, ec="none"))
        ax.add_patch(Circle((x - 0.11, y), 0.055, fc=K.rood, ec="none"))
        ax.add_patch(Circle((x + 0.11, y), 0.055, fc=K.rood, ec="none"))
    label(ax, 4.4, 1.32, r"CO$_2$", K.tekst, ha="center", va="bottom", fontsize=10)
    # stralen
    for y, a in [(0.85, 1.0), (1.0, 1.0), (1.15, 1.0)]:
        pijl(ax, (0.98, y), (1.5, y), K.rood, lw=1.4)
    for y, lw in [(0.85, 1.0), (1.15, 1.0)]:
        pijl(ax, (5.5, y), (6.05, y), K.rood, lw=lw)
    # filter
    ax.add_patch(plt.Rectangle((6.1, 0.55), 0.14, 0.9, fc=K.vlak_oker, ec=K.oker, lw=1.6))
    label(ax, 6.17, 1.55, "filter\n4.26 µm", K.oker, ha="center", va="bottom", fontsize=10.5)
    pijl(ax, (6.26, 1.0), (6.85, 1.0), K.rood, lw=1.0)
    # detector
    ax.add_patch(plt.Rectangle((6.9, 0.7), 0.45, 0.6, fc=K.vlak_paars, ec=K.paars, lw=1.6))
    label(ax, 7.12, 0.6, "detector", K.paars, ha="center", va="top", fontsize=10.5)
    label(ax, 3.5, 1.68, "hoe meer CO$_2$, hoe minder licht van 4.26 µm de detector bereikt",
          K.tekst, ha="center", va="bottom", fontsize=10.5)
    ax.set_xlim(0.1, 7.6)
    ax.set_ylim(-0.05, 2.05)
    return kader(fig)


def mo_stikstof():
    """Molecuulorbitaaldiagram van N2 (valentie-elektronen): bindingsorde 3."""
    fig, ax = figuur(7.0, 5.6)
    schema(fig, ax)
    ax.set_aspect("auto")
    xa, xb, xm = (0.0, 1.3), (6.0, 7.3), (2.45, 3.75)
    y2s, y2p = -2.2, 0.6
    mo = [("σ2s", -2.9, 1, K.accent), ("σ*2s", -1.5, 1, K.rood), ("π2p", -0.1, 2, K.accent),
          ("σ2p", 0.35, 1, K.accent), ("π*2p", 1.5, 2, K.rood), ("σ*2p", 2.4, 1, K.rood)]
    bezetting = {"σ2s": 2, "σ*2s": 2, "π2p": 4, "σ2p": 2, "π*2p": 0, "σ*2p": 0}

    def niveau(x0, x1, y, n, k=K.tekst):
        if n == 1:
            ax.plot([x0, x1], [y, y], color=k, lw=2.4, solid_capstyle="butt")
            return [(x0 + x1) / 2]
        w = (x1 - x0 - 0.15) / 2
        ax.plot([x0, x0 + w], [y, y], color=k, lw=2.4, solid_capstyle="butt")
        ax.plot([x1 - w, x1], [y, y], color=k, lw=2.4, solid_capstyle="butt")
        return [x0 + w / 2, x1 - w / 2]

    def pijltjes(xm_, y, n):
        for i in range(n):
            dx = -0.09 if i == 0 else 0.09
            y0, y1 = (y - 0.22, y + 0.22) if i == 0 else (y + 0.22, y - 0.22)
            ax.annotate("", xy=(xm_ + dx, y1), xytext=(xm_ + dx, y0),
                        arrowprops=dict(arrowstyle="-|>", color=K.blauw, lw=1.4, mutation_scale=9,
                                        shrinkA=0, shrinkB=0))

    for xs in (xa, xb):
        c0 = niveau(*xs, y2s, 1)
        pijltjes(c0[0], y2s, 2)
        w = (xs[1] - xs[0]) / 3
        for j in range(3):
            xx = (xs[0] + j * w + 0.04, xs[0] + (j + 1) * w - 0.04)
            ax.plot(xx, [y2p, y2p], color=K.tekst, lw=2.4, solid_capstyle="butt")
            pijltjes((xx[0] + xx[1]) / 2, y2p, 1)
    label(ax, 0.55, y2s - 0.45, "2$s$", K.zacht, ha="center", va="top", fontsize=10.5)
    label(ax, 0.55, y2p - 0.42, "2$p$", K.zacht, ha="center", va="top", fontsize=10.5)
    label(ax, 5.45, y2s - 0.45, "2$s$", K.zacht, ha="center", va="top", fontsize=10.5)
    label(ax, 5.45, y2p - 0.42, "2$p$", K.zacht, ha="center", va="top", fontsize=10.5)
    for naam, y, n, k in mo:
        xs = niveau(*xm, y, n, k)
        e = bezetting[naam]
        if n == 1:
            pijltjes(xs[0], y, e)
        else:
            for x in xs:
                pijltjes(x, y, e // 2)
        label(ax, xm[1] + 0.12, y, naam, k, va="center", fontsize=11)
    for y_at, ys in [(y2s, [-2.9, -1.5]), (y2p, [-0.1, 0.35, 1.5, 2.4])]:
        for y in ys:
            ax.plot([xa[1], xm[0]], [y_at, y], color=K.zacht, lw=0.9, ls=(0, (3, 3)))
            ax.plot([xb[0], xm[1]], [y_at, y], color=K.zacht, lw=0.9, ls=(0, (3, 3)))
    label(ax, 0.55, 3.0, "N", K.tekst, ha="center", fontsize=14)
    label(ax, 5.45, 3.0, "N", K.tekst, ha="center", fontsize=14)
    label(ax, 3.0, 3.0, r"N$_2$", K.tekst, ha="center", fontsize=14)
    label(ax, 3.0, -3.75, "bindingsorde = (8 − 2)/2 = 3", K.paars, ha="center", fontsize=12,
          bbox=dict(boxstyle="round,pad=0.35", fc=K.vlak_paars, ec="none"))
    pijl(ax, (-0.45, -3.3), (-0.45, 2.8), K.as_, lw=1.3)
    label(ax, -0.62, -0.2, "energie", K.tekst, rotation=90, ha="center", va="center", fontsize=11)
    ax.set_xlim(-0.8, 6.3)
    ax.set_ylim(-4.2, 3.4)
    return kader(fig)


def trillingen_co2():
    """De drie trillingen van CO2 en de trilling van N2: welke veranderen het dipoolmoment?"""
    fig, assen = plt.subplots(1, 4, figsize=(9.6, 3.6))
    gevallen = [
        (r"N$_2$", "strek", 2330, False, "dipool blijft 0"),
        (r"CO$_2$", "symmetrische strek", 1333, False, "dipool blijft 0"),
        (r"CO$_2$", "buiging", 667, True, "dipool verandert"),
        (r"CO$_2$", "asymmetrische strek", 2349, True, "dipool verandert"),
    ]
    for ax, (mol, naam, nu, actief, dip) in zip(assen, gevallen):
        schema(fig, ax)
        if mol == r"N$_2$":
            atomen = [(-0.45, 0, K.blauw, 0.22), (0.45, 0, K.blauw, 0.22)]
            pijlen = [((-0.45, 0), (-0.85, 0)), ((0.45, 0), (0.85, 0))]
        elif naam == "symmetrische strek":
            atomen = [(-0.75, 0, K.rood, 0.2), (0, 0, K.tekst, 0.17), (0.75, 0, K.rood, 0.2)]
            pijlen = [((-0.75, 0), (-1.12, 0)), ((0.75, 0), (1.12, 0))]
        elif naam == "buiging":
            atomen = [(-0.75, 0, K.rood, 0.2), (0, 0, K.tekst, 0.17), (0.75, 0, K.rood, 0.2)]
            pijlen = [((-0.75, 0), (-0.75, 0.4)), ((0.75, 0), (0.75, 0.4)), ((0, 0), (0, -0.4))]
        else:
            atomen = [(-0.75, 0, K.rood, 0.2), (0, 0, K.tekst, 0.17), (0.75, 0, K.rood, 0.2)]
            pijlen = [((-0.75, 0), (-0.4, 0)), ((0.75, 0), (1.1, 0)), ((0, 0), (-0.38, -0.0))]
        x = [a[0] for a in atomen]
        ax.plot([min(x), max(x)], [0, 0], color=K.zacht, lw=3, zorder=1)
        for xx, yy, k, r in atomen:
            ax.add_patch(Circle((xx, yy), r, fc=k, ec="none", zorder=3))
        for van, naar in pijlen:
            if naam == "asymmetrische strek" and van == (0, 0):
                pijl(ax, (0, 0.33), (-0.4, 0.33), K.groen, lw=2.0)
                continue
            pijl(ax, van, naar, K.groen, lw=2.0, zorder=4)
        label(ax, 0, 1.05, mol, K.tekst, ha="center", fontsize=13)
        label(ax, 0, 0.78, naam, K.zacht, ha="center", fontsize=10.5)
        label(ax, 0, -0.72, rf"{nu} cm$^{{-1}}$  ({1e4 / nu:.1f} µm)", K.tekst, ha="center", fontsize=10.5)
        k = K.accent if actief else K.rood
        label(ax, 0, -1.02, dip, k, ha="center", fontsize=10.5)
        label(ax, 0, -1.34, "IR-actief" if actief else "IR-inactief", k, ha="center", fontsize=12,
              fontweight="bold")
        ax.set_xlim(-1.25, 1.25)
        ax.set_ylim(-1.55, 1.3)
    return kader(fig)


def cp_co2_n2():
    """Warmtecapaciteit van N2 en CO2: model met gekwantiseerde trillingen tegenover metingen."""
    fig, ax = figuur(6.8, 4.5)
    R = 8.314
    T = np.linspace(100, 1500, 400)

    def cv_vib(nu, T):
        x = _C2 * nu / T
        return x**2 * np.exp(x) / np.expm1(x) ** 2

    cp_n2 = R * (3.5 + cv_vib(2330, T))
    cp_co2 = R * (3.5 + cv_vib(1333, T) + 2 * cv_vib(667, T) + cv_vib(2349, T))
    for cp, k, naam, ywaarde in [(cp_n2, K.blauw, r"N$_2$", 31.5), (cp_co2, K.rood, r"CO$_2$", 51)]:
        ax.plot(T, cp, color=k)
    # metingen (correlaties tabel H1, NIST, 300-1000 K)
    Tm = np.array([300, 400, 500, 600, 700, 800, 900, 1000])
    for (a, b, cc), k in [((28.5, 3.6e-4, 4.00e-6), K.blauw), ((23.9, 5.21e-2, -2.20e-5), K.rood)]:
        ax.plot(Tm, a + b * Tm + cc * Tm**2, "o", color=k, ms=6, mfc=K.achtergrond, mew=1.6, zorder=5)
    label(ax, 1480, 34.8, r"N$_2$", K.blauw, ha="right", fontsize=12)
    label(ax, 1480, 56.5, r"CO$_2$", K.rood, ha="right", fontsize=12)
    ax.axhline(3.5 * R, color=K.zacht, lw=1.0, ls=(0, (4, 3)))
    label(ax, 110, 3.5 * R - 0.6, r"$\frac{7}{2}R$: enkel translatie en rotatie", K.zacht, va="top", fontsize=10.5)
    label(ax, 560, 42.5, "lijnen: model met gekwantiseerde trillingen\nbolletjes: metingen (NIST)",
          K.tekst, fontsize=10.5, va="top")
    ax.set_xlim(100, 1500)
    ax.set_ylim(26, 60)
    ax.set_xlabel(r"temperatuur $T$ (K)")
    ax.set_ylabel(r"$C_{p,\mathrm{m}}$ (J mol$^{-1}$ K$^{-1}$)")
    return kader(fig)


# ======================================================== uitbreiding na feedback (H2)
def trillingsmodi():
    """(a) Staande golven in een holte: de trillingsmodi. (b) Gemiddelde energie per modus."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.2, 4.0), width_ratios=[1.05, 1])
    fig.get_layout_engine().set(w_pad=0.25)
    # (a) holte met staande golven
    schema(fig, a1)
    a1.set_aspect("auto")
    L = 4.0
    a1.add_patch(plt.Rectangle((0, -0.3), L, 5.0, fill=False, ec=K.as_, lw=2.4))
    a1.plot([L, L], [3.9, 4.25], color=K.achtergrond, lw=4, zorder=3)
    pijl(a1, (L + 0.05, 4.07), (L + 0.75, 4.07), K.oker, lw=1.4)
    label(a1, L + 0.12, 4.32, "gaatje", K.oker, fontsize=10)
    x = np.linspace(0, L, 300)
    kl = [K.rood, K.oker, K.groen, K.blauw]
    for n in range(1, 5):
        y0 = 0.35 + (n - 1) * 0.98
        a1.plot([0, L], [y0, y0], color=K.rand, lw=1)
        for s in (1, -1):
            a1.plot(x, y0 + s * 0.36 * np.sin(n * np.pi * x / L), color=kl[n - 1], lw=1.8 if s == 1 else 1.0,
                    ls="-" if s == 1 else (0, (3, 2)))
        label(a1, -0.15, y0, f"$n$ = {n}", kl[n - 1], ha="right", va="center", fontsize=11)
    label(a1, L / 2, -0.55, r"wanden: golf moet er nul zijn  $\Rightarrow$  $L = n\,\lambda/2$",
          K.tekst, ha="center", va="top", fontsize=10.5)
    label(a1, L / 2, 4.95, "(a) trillingsmodi in een holte", K.tekst, ha="center", va="bottom", fontsize=11.5)
    a1.set_xlim(-0.9, L + 0.9)
    a1.set_ylim(-1.1, 5.4)
    # (b) energie per modus
    T = 5000.0
    nu = np.linspace(0.01, 6, 400)  # in eenheden kT/h
    a2.plot(nu, np.ones_like(nu), color=K.tekst, lw=2.2)
    a2.plot(nu, nu / np.expm1(nu), color=K.blauw, lw=2.2)
    label(a2, 3.0, 1.06, r"klassiek: elke modus krijgt $kT$", K.tekst, ha="center", va="bottom", fontsize=10.5)
    label(a2, 2.35, 0.36, r"Planck: $\dfrac{h\nu}{e^{h\nu/kT}-1}$", K.blauw, fontsize=11)
    a2.axvline(1, color=K.zacht, lw=1, ls=(0, (2, 2)))
    label(a2, 1.08, 0.08, r"$h\nu = kT$", K.zacht, fontsize=10.5)
    a2.set_xlim(0, 6)
    a2.set_ylim(0, 1.3)
    a2.set_xlabel(r"frequentie $h\nu/kT$")
    a2.set_ylabel(r"gemiddelde energie per modus ($kT$)")
    a2.set_title("(b) energie per trillingsmodus", fontsize=11.5, color=K.tekst)
    return kader(fig)


def _M(lam_um, T):
    """Spectrale uitstraling volgens Planck in kW m^-2 µm^-1."""
    lam = lam_um * 1e-6
    with np.errstate(over="ignore"):
        return 2 * np.pi * h * c**2 / lam**5 / np.expm1(h * c / (lam * kB * T)) * 1e-6 / 1e3


def gloeiende_staaf():
    """(a) Planck-spectra van een gloeiende staaf, met Wien en Stefan-Boltzmann. (b) Verloop in het zichtbare."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.6, 4.2), width_ratios=[1.25, 1])
    fig.get_layout_engine().set(w_pad=0.25)
    s = 5.670374e-8
    lam = np.linspace(0.2, 8, 800)
    a1.axvspan(0.38, 0.75, color=K.vlak_grijs, lw=0)
    label(a1, 0.56, 92, "zicht-\nbaar", K.zacht, ha="center", va="top", fontsize=9.5)
    kl = {1000: K.rood, 1250: K.oker, 1500: K.blauw}
    for T, k in kl.items():
        M = _M(lam, T)
        a1.plot(lam, M, color=k, lw=2)
        a1.fill_between(lam, M, color=k, alpha=0.08, lw=0)
        lm = 2897.8 / T
        a1.plot([lm], [_M(np.array([lm]), T)[0]], "o", color=k, ms=5)
        label(a1, 4.4, {1000: 52, 1250: 62, 1500: 72}[T], f"{T} K: oppervlak = {s * T**4 / 1e3:.0f} kW/m²",
              k, fontsize=10)
    Tw = np.linspace(950, 1650, 50)
    lw = 2897.8 / Tw
    a1.plot(lw, [_M(np.array([l]), t)[0] for l, t in zip(lw, Tw)], color=K.zacht, lw=1.2, ls=(0, (3, 2)))
    label(a1, 2.05, 101, r"maxima: $\lambda_{\max}T$ = 2898 µm K", K.zacht, fontsize=10)
    a1.set_xlim(0, 8)
    a1.set_ylim(0, 110)
    a1.set_xlabel(r"golflengte $\lambda$ (µm)")
    a1.set_ylabel(r"uitgestraald vermogen (kW m$^{-2}$ µm$^{-1}$)")
    a1.set_title("(a) het meeste is onzichtbaar infrarood", fontsize=11.5, color=K.tekst)
    # (b) zichtbaar gebied, relatief t.o.v. 700 nm
    lv = np.linspace(0.4, 0.7, 200)
    _regenboog(a2, 400, 700, 3e-6, 5.5e-6)
    for T, naam, k in [(1000, "1000 K, donkerrood", K.rood), (1500, "1500 K, oranje", K.oker),
                       (2800, "2800 K, gloeilamp", K.groen), (5800, "5800 K, zon: wit", K.blauw)]:
        r = _M(lv, T) / _M(np.array([0.7]), T)[0]
        a2.plot(lv * 1e3, r, color=k, lw=2, label=naam)
    a2.legend(loc="lower right", fontsize=9.5, frameon=False)
    a2.set_yscale("log")
    a2.set_xlim(400, 700)
    a2.set_ylim(3e-6, 5)
    a2.set_xlabel(r"golflengte $\lambda$ (nm)")
    a2.set_ylabel("intensiteit t.o.v. rood (700 nm)")
    a2.set_title("(b) waarom de kleur verschuift", fontsize=11.5, color=K.tekst)
    return kader(fig)


def foto_opstelling():
    """(a) Opstelling van het foto-elektrisch experiment. (b) Stroom tegen spanning."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.6, 4.2), width_ratios=[1.1, 1])
    fig.get_layout_engine().set(w_pad=0.25)
    schema(fig, a1)
    from matplotlib.patches import FancyBboxPatch
    a1.add_patch(FancyBboxPatch((0.5, 1.6), 5.0, 2.3, boxstyle="round,pad=0,rounding_size=0.6",
                                fc=K.vlak_accent, ec=K.accent, lw=1.6))
    label(a1, 3.0, 4.0, "vacuümbuis", K.accent, ha="center", va="bottom", fontsize=10.5)
    a1.add_patch(plt.Rectangle((0.95, 1.95), 0.22, 1.6, fc=K.zacht, ec=K.as_))
    a1.add_patch(plt.Rectangle((4.85, 1.95), 0.22, 1.6, fc=K.zacht, ec=K.as_))
    label(a1, 1.06, 1.85, "metaal", K.tekst, ha="center", va="top", fontsize=10)
    label(a1, 4.96, 1.85, "collector", K.tekst, ha="center", va="top", fontsize=10)
    # licht
    t = np.linspace(0, 1, 100)
    for dy in (0, 0.45):
        xs = 2.6 - 1.35 * t
        ys = 4.9 - 1.6 * t - dy
        nx, ny = 1.6, -1.35
        nn = np.hypot(nx, ny)
        a1.plot(xs + 0.09 * np.sin(2 * np.pi * 7 * t) * nx / nn, ys + 0.09 * np.sin(2 * np.pi * 7 * t) * ny / nn,
                color=K.paars, lw=1.6)
    label(a1, 2.75, 4.95, r"licht, frequentie $\nu$", K.paars, fontsize=10.5)
    for y in (2.35, 2.75, 3.15):
        pijl(a1, (1.25, y), (4.75, y + 0.05), K.blauw, lw=1.3)
    label(a1, 3.0, 2.85, "e$^-$", K.blauw, ha="center", va="bottom", fontsize=11, bbox=achter())
    # kring
    a1.plot([1.06, 1.06, 2.4], [1.95, 0.4, 0.4], color=K.as_, lw=1.4)
    a1.plot([3.6, 4.96, 4.96], [0.4, 0.4, 1.95], color=K.as_, lw=1.4)
    a1.add_patch(Circle((2.7, 0.4), 0.3, fc=K.achtergrond, ec=K.as_, lw=1.4))
    label(a1, 2.7, 0.4, "A", K.tekst, ha="center", va="center", fontsize=11)
    a1.plot([3.0, 3.25], [0.4, 0.4], color=K.as_, lw=1.4)
    a1.plot([3.25, 3.25], [0.15, 0.65], color=K.as_, lw=2.4)
    a1.plot([3.4, 3.4], [0.25, 0.55], color=K.as_, lw=1.4)
    a1.plot([3.4, 3.6], [0.4, 0.4], color=K.as_, lw=1.4)
    pijl(a1, (3.0, 0.0), (3.65, 0.8), K.oker, lw=1.2)
    label(a1, 3.32, -0.05, "regelbare spanning $U$", K.oker, ha="center", va="top", fontsize=10)
    label(a1, 2.7, 0.85, "stroom", K.tekst, ha="center", va="bottom", fontsize=9.5)
    a1.set_xlim(0.2, 6.0)
    a1.set_ylim(-0.6, 5.3)
    label(a1, 3.0, 5.25, "(a) opstelling", K.tekst, ha="center", va="bottom", fontsize=11.5)
    # (b) I-U
    U = np.linspace(-3.2, 2, 400)

    def I(Us, Imax):
        f = np.clip(1 + U / Us, 0, None) ** 1.5
        f = np.where(U > 0, 1 - 0.0 * U, np.minimum(f, 1))
        return Imax * np.where(U > 0, 1, f)

    a2.axhline(0, color=K.as_, lw=1)
    a2.axvline(0, color=K.as_, lw=1)
    a2.plot(U, I(1.2, 1.0), color=K.rood, lw=2)
    a2.plot(U, I(1.2, 2.0), color=K.rood, lw=2, ls=(0, (5, 2)))
    a2.plot(U, I(2.6, 1.0), color=K.blauw, lw=2)
    label(a2, 0.25, 2.07, "rood licht, dubbele intensiteit", K.rood, fontsize=10)
    label(a2, 0.25, 1.1, "rood licht", K.rood, fontsize=10)
    label(a2, 0.25, 0.8, "blauw licht", K.blauw, fontsize=10)
    for Us, k in [(1.2, K.rood), (2.6, K.blauw)]:
        a2.plot([-Us], [0], "o", color=k, ms=6)
        label(a2, -Us, -0.13, rf"$-U_s$", k, ha="center", va="top", fontsize=10.5)
    label(a2, -1.55, 1.55, "tegenspanning:\nenkel snelle elektronen\nhalen de collector", K.zacht,
          ha="center", fontsize=9.5)
    a2.set_xlim(-3.2, 2)
    a2.set_ylim(-0.45, 2.45)
    a2.set_yticks([])
    a2.set_xlabel("spanning $U$ (V)")
    a2.set_ylabel("stroom $I$")
    a2.set_title("(b) metingen", fontsize=11.5, color=K.tekst)
    return kader(fig)


def stralingsbalans_aarde():
    """Stralingsbalans van de aarde: zonlicht op de doorsnede, uitstraling over het hele oppervlak."""
    fig, ax = figuur(8.0, 4.2)
    schema(fig, ax)
    R = 1.4
    ax.add_patch(Circle((0, 0), R, fc=K.vlak_blauw, ec=K.blauw, lw=2, zorder=3))
    label(ax, 0, 0.2, "aarde", K.blauw, ha="center", va="center", fontsize=12, zorder=4)
    label(ax, 0, -0.3, "temperatuur $T$", K.blauw, ha="center", va="center", fontsize=10.5, zorder=4)
    # zonnestralen
    for y in np.linspace(-R * 0.9, R * 0.9, 7):
        xe = -np.sqrt(R**2 - y**2)
        pijl(ax, (-6.2, y), (xe, y), K.oker, lw=1.5)
    label(ax, -6.3, R + 0.55, "zonlicht\n$S$ = 1361 W/m²", K.oker, ha="left", va="bottom", fontsize=11)
    # doorsnede
    ax.plot([-3.4, -3.4], [-R, R], color=K.oker, lw=3, alpha=0.6)
    label(ax, -3.4, -R - 0.15, r"doorsnede $\pi r^2$" + "\nvangt het licht", K.oker, ha="center", va="top",
          fontsize=10.5)
    # weerkaatsing
    for y in (0.8, -0.5):
        xe = -np.sqrt(R**2 - y**2)
        pijl(ax, (xe, y), (xe - 1.3, y + 0.75), K.zacht, lw=1.4)
    label(ax, -2.0, 1.95, "30 % weerkaatst\n(wolken, ijs)", K.zacht, ha="center", va="bottom", fontsize=10)
    # IR-uitstraling over het hele oppervlak
    for a in np.radians(np.arange(0, 360, 30)):
        if 140 < np.degrees(a) < 220:
            continue
        p0 = np.array([np.cos(a), np.sin(a)]) * (R + 0.08)
        d = np.array([np.cos(a), np.sin(a)])
        n = np.array([-d[1], d[0]])
        t = np.linspace(0, 0.85, 60)
        pts = p0[None, :] + t[:, None] * d[None, :] + 0.07 * np.sin(2 * np.pi * t / 0.21)[:, None] * n[None, :]
        ax.plot(pts[:, 0], pts[:, 1], color=K.rood, lw=1.4)
        pijl(ax, pts[-3], p0 + 1.0 * d, K.rood, lw=1.4)
    label(ax, 2.7, 1.2, "infrarood uit het\nvolledige oppervlak $4\\pi r^2$:\n" + r"$\sigma T^4 \cdot 4\pi r^2$",
          K.rood, ha="left", va="center", fontsize=10.5)
    label(ax, -6.3, -2.2, r"in: $(1-0.30)\,S\,\pi r^2$", K.oker, ha="left", va="center", fontsize=11.5)
    label(ax, 2.7, -2.2, r"uit: $\sigma T^4\, 4\pi r^2$", K.rood, ha="left", va="center", fontsize=11.5)
    ax.set_xlim(-6.5, 6.2)
    ax.set_ylim(-2.6, 2.8)
    return kader(fig)


def waterstof_opstelling():
    """Opstelling: gasontladingsbuis met waterstof, spleet, prisma, scherm met de Balmerlijnen."""
    fig, ax = figuur(8.6, 3.6)
    schema(fig, ax)
    ax.set_aspect("auto")
    from matplotlib.patches import FancyBboxPatch, Polygon
    ax.add_patch(FancyBboxPatch((0.2, 1.55), 1.9, 0.5, boxstyle="round,pad=0,rounding_size=0.25",
                                fc=K.vlak_paars, ec=K.paars, lw=1.6))
    label(ax, 1.15, 1.8, "H$_2$", K.paars, ha="center", va="center", fontsize=11)
    label(ax, 1.15, 1.45, "gasontladingsbuis\n(hoogspanning)", K.paars, ha="center", va="top", fontsize=10)
    # spleet
    ax.plot([3.0, 3.0], [1.15, 1.72], color=K.as_, lw=3)
    ax.plot([3.0, 3.0], [1.88, 2.45], color=K.as_, lw=3)
    label(ax, 3.0, 2.55, "spleet", K.tekst, ha="center", va="bottom", fontsize=10)
    ax.plot([2.15, 4.6], [1.8, 1.8], color=K.zacht, lw=2.5)
    # prisma
    ax.add_patch(Polygon([[4.3, 1.05], [5.5, 1.05], [4.9, 2.65]], closed=True, fc=K.vlak_accent, ec=K.accent, lw=1.6))
    label(ax, 4.9, 0.95, "prisma\n(of rooster)", K.accent, ha="center", va="top", fontsize=10)
    lijnen = [(656, "656 nm"), (486, "486 nm"), (434, "434 nm"), (410, "410 nm")]
    xs = 8.4
    for i, (l, t) in enumerate(lijnen):
        y = 2.5 - (656 - l) / (656 - 410) * 1.6
        k = _golflengte_kleur(l)
        ax.plot([5.15, xs], [1.75, y], color=k, lw=1.8)
        ax.plot([xs, xs + 0.25], [y, y], color=k, lw=4, solid_capstyle="butt")
        label(ax, xs + 0.4, y, t, k, va="center", fontsize=10.5)
    ax.plot([xs + 0.12, xs + 0.12], [0.65, 2.7], color=K.as_, lw=1)
    label(ax, xs + 0.12, 0.55, "scherm of\nfotoplaat", K.tekst, ha="center", va="top", fontsize=10)
    label(ax, 7.0, 2.85, "enkel vier scherpe\nzichtbare lijnen", K.tekst, ha="center", va="bottom", fontsize=10.5)
    ax.set_xlim(0, 10)
    ax.set_ylim(0.0, 3.4)
    return kader(fig)


def golffunctie_betekenis():
    """Een golffunctie (reëel en imaginair deel) en de waarschijnlijkheidsdichtheid psi*psi."""
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.4, 5.6), sharex=True)
    fig.get_layout_engine().set(h_pad=0.15)
    x = np.linspace(0, 10, 1000)
    x0, s, k = 5.0, 1.0, 2 * np.pi / 0.8
    env = np.exp(-(x - x0) ** 2 / (4 * s**2))
    A = 1 / (2 * np.pi * s**2) ** 0.25
    psi = A * env * np.exp(1j * k * x)
    a1.plot(x, psi.real, color=K.blauw, lw=1.8)
    a1.plot(x, psi.imag, color=K.oker, lw=1.4, ls=(0, (4, 2)))
    a1.plot(x, np.abs(psi), color=K.zacht, lw=1.2)
    a1.plot(x, -np.abs(psi), color=K.zacht, lw=1.2)
    a1.axhline(0, color=K.as_, lw=0.8)
    label(a1, 0.3, 0.42, r"reëel deel van $\psi$", K.blauw, fontsize=10.5)
    label(a1, 0.3, 0.27, r"imaginair deel van $\psi$", K.oker, fontsize=10.5)
    label(a1, 7.1, 0.33, r"omhullende $|\psi|$", K.zacht, fontsize=10.5)
    a1.set_ylabel(r"$\psi(x)$ (nm$^{-1/2}$)")
    a1.set_ylim(-0.75, 0.75)
    a1.set_title(r"(a) de golffunctie: amplitude en fase, kan positief, negatief en complex zijn",
                 fontsize=11, color=K.tekst)
    P = np.abs(psi) ** 2
    a2.plot(x, P, color=K.accent, lw=2)
    m = (x > 5.5) & (x < 6.5)
    a2.fill_between(x[m], P[m], color=K.accent, alpha=0.3, lw=0)
    frac = (P[m].sum()) * (x[1] - x[0])
    label(a2, 6.6, 0.3, f"kans om het deeltje tussen\n5.5 en 6.5 nm te vinden:\noppervlak = {frac:.2f}",
          K.accent, fontsize=10.5)
    label(a2, 0.3, 0.33, r"$\psi^*\psi = |\psi|^2 \geq 0$" + "\ntotale oppervlak = 1", K.accent, fontsize=10.5)
    a2.set_ylim(0, 0.45)
    a2.set_xlim(0, 10)
    a2.set_xlabel("positie $x$ (nm)")
    a2.set_ylabel(r"$\psi^*\psi$ (nm$^{-1}$)")
    a2.set_title(r"(b) de waarschijnlijkheidsdichtheid: altijd reëel en positief", fontsize=11, color=K.tekst)
    return kader(fig)


def deeltje_doos():
    """Deeltje in een doos: energieniveaus, golffuncties en waarschijnlijkheidsdichtheden."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.4, 4.6), sharey=True)
    fig.get_layout_engine().set(w_pad=0.3)
    x = np.linspace(0, 1, 300)
    kl = [K.rood, K.oker, K.groen, K.blauw]
    for ax, titel in [(a1, r"(a) golffunctie $\psi_n$"), (a2, r"(b) kansdichtheid $\psi_n^*\psi_n$")]:
        ax.axvline(0, color=K.as_, lw=2.4)
        ax.axvline(1, color=K.as_, lw=2.4)
        ax.set_title(titel, fontsize=11.5, color=K.tekst)
        ax.set_xlim(-0.08, 1.08)
        ax.set_xticks([0, 0.5, 1], ["0", "$L/2$", "$L$"])
        ax.set_xlabel("positie $x$")
    for n in range(1, 5):
        E = n**2
        psi = np.sin(n * np.pi * x)
        for ax, y in [(a1, 1.6 * psi), (a2, 2.4 * psi**2)]:
            ax.plot([0, 1], [E, E], color=K.rand, lw=1)
            ax.plot(x, E + y, color=kl[n - 1], lw=2)
        label(a1, -0.1, E, f"$n$ = {n}", kl[n - 1], ha="right", va="center", fontsize=10.5)
        label(a2, 1.1, E, f"$E_{n}$ = {n**2}$E_1$" if n > 1 else "$E_1$", kl[n - 1], ha="left", va="center",
              fontsize=10.5)
    a1.set_ylabel(r"energie $E_n = n^2 h^2/(8mL^2)$", labelpad=40)
    a1.set_yticks([])
    a1.set_ylim(0, 19)
    return kader(fig)


def radiale_1s():
    """Waterstof 1s: kansdichtheid psi^2 en radiale verdeling 4 pi r^2 psi^2; maximum bij a0."""
    fig, ax = figuur(7.0, 4.2)
    r = np.linspace(0, 6, 1200)  # in a0
    psi2 = np.exp(-2 * r)
    P = 4 * r**2 * np.exp(-2 * r)
    ax.plot(r, psi2, color=K.blauw, lw=2)
    ax.plot(r, P / P.max(), color=K.accent, lw=2.2)
    C = np.cumsum(P) / P.sum()
    r90 = r[np.searchsorted(C, 0.9)]
    ax.fill_between(r[r <= r90], P[r <= r90] / P.max(), color=K.accent, alpha=0.12, lw=0)
    ax.axvline(1, color=K.accent, lw=1, ls=(0, (3, 2)))
    label(ax, 1.08, 1.03, r"maximum bij $r = a_0$ = 52.9 pm" + "\n(de straal van Bohr)", K.accent, fontsize=10.5)
    label(ax, 3.0, 0.95, r"$\psi^*\psi$: kans per volume," + "\nmaximaal in de kern", K.blauw, fontsize=10.5)
    pijl(ax, (2.95, 0.98), (0.32, 0.56), K.blauw, lw=1.1)
    label(ax, 3.0, 0.62, r"$4\pi r^2\,\psi^*\psi$: kans per afstand" + "\n(schil met dikte d$r$)",
          K.accent, fontsize=10.5)
    pijl(ax, (2.95, 0.66), (2.05, 0.52), K.accent, lw=1.1)
    ax.axvline(r90, color=K.zacht, lw=1, ls=(0, (2, 2)))
    label(ax, 3.6, 0.28, f"gearceerd: 90 % van de kans,\nbinnen {r90:.2f} $a_0$", K.zacht, fontsize=10)
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 1.3)
    ax.set_xlabel(r"afstand tot de kern $r/a_0$")
    ax.set_ylabel("relatieve waarde (maximum = 1)")
    return kader(fig)


def energieschalen():
    """Energiestap per mol voor translatie, rotatie, vibratie en elektronische overgangen (log-schaal)."""
    fig, ax = figuur(8.0, 4.0)
    RT = 8.314e-3 * 298  # kJ/mol
    trans = 3 * h**2 / (8 * 4.652e-26 * 0.10**2) * NA / 1e3        # N2 in vat van 10 cm
    rot = 2 * (1.054571817e-34) ** 2 / (2 * 2.646e-47) * NA / 1e3  # HCl, J = 0 -> 1
    vib = h * c * 2143e2 * NA / 1e3                                # CO
    rijen = [
        ("translatie\n(N$_2$ in een vat)", trans / 3, trans * 3, trans, K.blauw, "(continu)"),
        ("rotatie\n(HCl)", 0.01, 0.5, rot, K.groen, "microgolven"),
        ("vibratie\n(CO)", 5, 50, vib, K.oker, "infrarood"),
        ("elektronisch\n(Na, H)", 200, 1000, 450, K.rood, "zichtbaar en UV"),
    ]
    teksten = [r"$2\times10^{-19}$ kJ/mol", f"{rot:.2f} kJ/mol", f"{vib:.0f} kJ/mol", "200 tot 1000 kJ/mol"]
    for i, ((naam, lo, hi, w, k, gebied), tekst) in enumerate(zip(rijen, teksten)):
        y = len(rijen) - 1 - i
        ax.barh(y, np.log10(hi) - np.log10(lo), left=np.log10(lo), height=0.5, color=k, alpha=0.25,
                lw=0)
        ax.plot([np.log10(w)], [y], "o", color=k, ms=8)
        ax.text(-21.3, y, naam, color=k, ha="right", va="center", fontsize=11)
        ax.text(4.4, y, gebied, color=k, ha="left", va="center", fontsize=11)
        ax.text(np.log10(lo) if i >= 2 else np.log10(w), y + 0.34, tekst, color=k,
                ha="left" if i >= 2 else "center", va="bottom", fontsize=9.5)
    ax.axvline(np.log10(RT), color=K.accent, lw=1.6, ls=(0, (4, 2)))
    label(ax, np.log10(RT) + 0.25, 3.62, "$RT$ = 2.48 kJ/mol\n(298 K)", K.accent, fontsize=10.5, va="top")
    label(ax, -12, -0.75, "← klassiek: veel niveaus bezet", K.zacht, ha="center", fontsize=10.5)
    label(ax, 2.6, -0.75, "bevroren →", K.zacht, ha="center", fontsize=10.5)
    ticks = list(range(-20, 5, 4))
    ax.set_xticks(ticks, [f"$10^{{{t}}}$" for t in ticks])
    ax.set_xlim(-21, 4.2)
    ax.set_ylim(-1.0, 3.8)
    ax.set_yticks([])
    for s in ("left", "right", "top"):
        ax.spines[s].set_visible(False)
    ax.set_xlabel("energiestap per mol (kJ/mol, logaritmische schaal)")
    fig.get_layout_engine().set(rect=(0.13, 0, 0.73, 1))
    return kader(fig)


def overlap_sigma_pi():
    """Bindend en antibindend sigma (1s) en pi (2p): golffunctie en kansdichtheid langs/rond de as."""
    fig, axs = plt.subplots(2, 2, figsize=(8.4, 5.6))
    fig.get_layout_engine().set(w_pad=0.2, h_pad=0.2)
    n = 300
    x = np.linspace(-3.2, 3.2, n)
    y = np.linspace(-3.0, 3.0, n)
    X, Y = np.meshgrid(x, y)
    d = 0.75  # halve kernafstand

    def s(xc):
        return np.exp(-np.hypot(X - xc, Y))

    def p(xc):  # p-orbitaal loodrecht op de as (lobben in +y en -y)
        return Y * np.exp(-np.hypot(X - xc, Y) / 0.75)

    gevallen = [
        ("(a) σ: in fase → bindend", s(-d) + s(d), K.accent),
        ("(b) σ*: in tegenfase → antibindend", s(-d) - s(d), K.rood),
        ("(c) π: in fase → bindend", p(-d) + p(d), K.accent),
        ("(d) π*: in tegenfase → antibindend", p(-d) - p(d), K.rood),
    ]
    from matplotlib.colors import LinearSegmentedColormap
    cmap = LinearSegmentedColormap.from_list("teken", [K.rood, K.achtergrond, K.accent])
    for ax, (titel, psi, k) in zip(axs.flat, gevallen):
        schema(fig, ax)
        m = np.abs(psi).max()
        dichtheid = (psi / m) ** 2 * np.sign(psi)
        ax.imshow(dichtheid, extent=(x[0], x[-1], y[0], y[-1]), origin="lower", cmap=cmap, vmin=-1,
                  vmax=1, interpolation="bilinear")
        ax.contour(X, Y, psi / m, levels=[-0.5, -0.2, 0.2, 0.5], colors=[K.rood, K.rood, K.accent, K.accent],
                   linewidths=0.8)
        ax.axhline(0, color=K.zacht, lw=0.6, ls=(0, (3, 3)))
        for xc in (-d, d):
            ax.plot(xc, 0, "o", color=K.tekst, ms=5)
        if "antibindend" in titel:
            ax.axvline(0, color=K.tekst, lw=1.1, ls=(0, (2, 2)))
            label(ax, 0.1, -2.85, "knoopvlak", K.tekst, fontsize=9.5)
        ax.set_title(titel, fontsize=11.5, color=k)
    return kader(fig)


def orbitaalniveaus():
    """Orbitaalenergieën: waterstof (enkel n) tegenover een veel-elektronatoom (s < p < d, 4s onder 3d)."""
    fig, ax = figuur(7.6, 5.2)
    schema(fig, ax)
    ax.set_aspect("auto")
    kl = {"s": K.accent, "p": K.blauw, "d": K.oker}
    breedte, tussen = 0.32, 0.06

    def hokjes(xc, y, aantal, k):
        tot = aantal * breedte + (aantal - 1) * tussen
        for i in range(aantal):
            x0 = xc - tot / 2 + i * (breedte + tussen)
            ax.plot([x0, x0 + breedte], [y, y], color=k, lw=2.6, solid_capstyle="butt")
        return xc + tot / 2

    # waterstof: E ~ -1/n^2
    xH = {"s": 0.5, "p": 1.45, "d": 3.0}
    for nq in (1, 2, 3, 4):
        yH = -13.6 / nq**2
        for sub, aantal in (("s", 1), ("p", 3), ("d", 5)):
            if (sub == "p" and nq < 2) or (sub == "d" and nq < 3):
                continue
            hokjes(xH[sub], yH, aantal, kl[sub])
        label(ax, -0.05, yH, f"$n$ = {nq}", K.zacht, ha="right", va="center", fontsize=10)
    label(ax, 1.6, 1.0, "waterstof", K.tekst, ha="center", fontsize=12.5)
    # veel-elektronatoom (schematisch, in volgorde van opvulling)
    niveaus = [("1s", -13.0, 1), ("2s", -8.6, 1), ("2p", -7.2, 3), ("3s", -5.3, 1), ("3p", -4.3, 3),
               ("4s", -2.9, 1), ("3d", -2.3, 5), ("4p", -1.5, 3)]
    xs = {"s": 5.4, "p": 6.35, "d": 7.95}
    for naam, y, aantal in niveaus:
        sub = naam[1]
        rechts = hokjes(xs[sub], y, aantal, kl[sub])
        label(ax, rechts + 0.12, y, naam, kl[sub], va="center", fontsize=10.5)
    label(ax, 6.7, 1.0, "atoom met meer elektronen", K.tekst, ha="center", fontsize=12.5)
    label(ax, 4.8, -2.9, "4s ligt\nonder 3d", K.rood, ha="center", va="center", fontsize=10)
    for sub, xx in xH.items():
        label(ax, xx, -14.6, sub, kl[sub], ha="center", va="top", fontsize=11)
    pijl(ax, (-0.85, -14), (-0.85, 0.3), K.as_, lw=1.3)
    label(ax, -1.0, -7, "energie", K.tekst, rotation=90, ha="center", va="center", fontsize=11)
    ax.set_xlim(-1.2, 9.4)
    ax.set_ylim(-15.4, 1.8)
    return kader(fig)


def ionisatie_energie():
    """Eerste ionisatie-energie Z = 1..20 (NIST ASD), met edelgassen en alkalimetalen gemarkeerd."""
    fig, ax = figuur(7.6, 4.4)
    sym = ["H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne", "Na", "Mg", "Al", "Si", "P", "S", "Cl",
           "Ar", "K", "Ca"]
    I = [1312.0, 2372.3, 520.2, 899.5, 800.6, 1086.5, 1402.3, 1313.9, 1681.0, 2080.7, 495.8, 737.7,
         577.5, 786.5, 1011.8, 999.6, 1251.2, 1520.6, 418.8, 589.8]
    Z = np.arange(1, 21)
    for x in (2.5, 10.5, 18.5):
        ax.axvline(x, color=K.rand, lw=1)
    ax.plot(Z, I, color=K.accent, lw=1.6, zorder=1)
    for z, s_, i in zip(Z, sym, I):
        k = K.paars if s_ in ("He", "Ne", "Ar") else K.rood if s_ in ("Li", "Na", "K") else K.accent
        ax.plot(z, i, "o", color=k, ms=7 if k != K.accent else 5, zorder=2)
        dy = 60 if s_ not in ("Li", "Na", "K") else -70
        ax.text(z, i + dy, s_, color=k, ha="center", va="bottom" if dy > 0 else "top", fontsize=9.5)
    label(ax, 3.2, 2330, "edelgassen:\nvolle schil", K.paars, fontsize=10.5, va="top")
    label(ax, 11.6, 300, "alkalimetalen: één elektron\nin een nieuwe schil", K.rood, fontsize=10.5, va="center")
    for x, t in ((1.5, "rij 1"), (6.5, "rij 2"), (14.5, "rij 3"), (19.5, "rij 4")):
        ax.text(x, 2580, t, color=K.zacht, ha="center", fontsize=10)
    ax.set_xticks(Z[::1], [str(z) if z % 2 == 0 or z == 1 else "" for z in Z])
    ax.set_xlim(0.4, 20.6)
    ax.set_ylim(150, 2700)
    ax.set_xlabel("atoomnummer $Z$")
    ax.set_ylabel("eerste ionisatie-energie (kJ/mol)")
    return kader(fig)


def harmonische_oscillator():
    """Harmonische put met niveaus (v + 1/2) h nu, golffuncties, nulpuntsenergie en echte (Morse) put."""
    from math import factorial
    fig, ax = figuur(7.0, 4.8)
    x = np.linspace(-4.2, 4.2, 600)  # dimensieloze uitwijking
    V = 0.5 * x**2  # in eenheden h nu
    ax.plot(x, V, color=K.tekst, lw=2)
    # Morse-put met dezelfde kromming in het minimum: D (1 - e^{-a x})^2, 2 D a^2 = 1
    D = 20.0
    a = np.sqrt(1 / (2 * D))
    xm = np.linspace(-2.6, 4.2, 400)
    ax.plot(xm, D * (1 - np.exp(-a * xm)) ** 2, color=K.zacht, lw=1.4, ls=(0, (3, 2)))
    kl = [K.accent, K.blauw, K.oker, K.rood]

    def herm(nv, t):
        H = [np.ones_like(t), 2 * t]
        for k in range(2, nv + 1):
            H.append(2 * t * H[-1] - 2 * (k - 1) * H[-2])
        return H[nv]

    for v in range(4):
        E = v + 0.5
        xt = np.sqrt(2 * E)
        ax.plot([-xt, xt], [E, E], color=kl[v], lw=1.4)
        psi = herm(v, x) * np.exp(-x**2 / 2) / np.sqrt(2**v * factorial(v) * np.sqrt(np.pi))
        mask = np.abs(x) < 3.6
        ax.plot(x[mask], E + 0.55 * psi[mask], color=kl[v], lw=1.8)
        label(ax, 4.35, E, f"$v$ = {v}", kl[v], va="center", fontsize=10.5)
    pijl(ax, (-3.3, 0.5), (-3.3, 1.5), K.paars, lw=1.2, stijl="<|-|>")
    label(ax, -3.45, 1.0, r"$h\nu$", K.paars, ha="right", va="center", fontsize=11)
    pijl(ax, (-2.3, 0.0), (-2.3, 0.5), K.paars, lw=1.2, stijl="<|-|>")
    label(ax, -2.45, 0.22, r"$\frac{1}{2}h\nu$", K.paars, ha="right", va="center", fontsize=11)
    ax.plot([-2.6, 0], [0, 0], color=K.paars, lw=0.8, ls=(0, (2, 2)))
    label(ax, -4.3, 4.75, r"$V = \frac{1}{2}kx^2$", K.tekst, fontsize=11)
    label(ax, 4.2, 4.85, "echte binding", K.zacht, ha="center", fontsize=10)
    ax.set_xlim(-4.4, 5.3)
    ax.set_ylim(-0.3, 5.2)
    ax.set_xticks([0], ["0"])
    ax.set_yticks([])
    ax.set_xlabel("uitwijking $x = r - r_e$")
    ax.set_ylabel("energie")
    return kader(fig)


def starre_rotator():
    """(a) Twee massa's rond hun zwaartepunt; (b) rotatieniveaus J(J+1) met overgangen Delta J = +1."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.6, 4.4), gridspec_kw=dict(width_ratios=[1, 1.05]))
    schema(fig, a1)
    m1, m2, r = 1.0, 3.0, 3.0
    r1, r2 = m2 * r / (m1 + m2), m1 * r / (m1 + m2)
    a1.add_patch(Circle((-r1, 0), 0.28, color=K.blauw))
    a1.add_patch(Circle((r2, 0), 0.5, color=K.groen))
    a1.plot([-r1, r2], [0, 0], color=K.zacht, lw=2, zorder=0)
    a1.plot(0, 0, "+", color=K.rood, ms=14, mew=2)
    label(a1, 0.05, -0.55, "zwaartepunt", K.rood, ha="center", va="top", fontsize=10)
    label(a1, -r1, 0.45, "$m_1$", K.blauw, ha="center", fontsize=11)
    label(a1, r2, 0.65, "$m_2$", K.groen, ha="center", fontsize=11)
    for (x0, x1, y_, t, k) in ((-r1, 0, -1.25, "$r_1$", K.blauw), (0, r2, -1.25, "$r_2$", K.groen),
                               (-r1, r2, -1.85, "$r$", K.tekst)):
        pijl(a1, (x0, y_), (x1, y_), k, lw=1.1, stijl="<|-|>")
        label(a1, (x0 + x1) / 2, y_ - 0.08, t, k, ha="center", va="top", fontsize=10.5)
    th = np.linspace(0.6 * np.pi, 2.3 * np.pi, 100)
    ex, ey = 0.55 * np.cos(th), 1.55 + 0.16 * np.sin(th)
    a1.plot(ex, ey, color=K.accent, lw=1.3)
    pijl(a1, (ex[-2], ey[-2]), (ex[-1], ey[-1]), K.accent, lw=1.3)
    a1.plot([0, 0], [-0.3, 1.9], color=K.accent, lw=1, ls=(0, (3, 2)))
    label(a1, 0.25, 2.0, r"as, hoeksnelheid $\omega$", K.accent, fontsize=10)
    a1.set_xlim(-3.0, 1.8)
    a1.set_ylim(-2.6, 2.4)
    a1.set_title("(a) model", fontsize=11.5, color=K.tekst)

    kl = [K.accent, K.blauw, K.groen, K.oker, K.rood]
    for J in range(5):
        E = J * (J + 1)
        a2.plot([0, 3.2], [E, E], color=kl[J], lw=2)
        label(a2, 3.3, E, f"$J$ = {J}:  {E}" + r"$\,\hbar^2/2I$" + f"   ({2*J+1}×)", kl[J], va="center",
              fontsize=10)
        if J < 4:
            xx = 0.4 + 0.6 * J
            pijl(a2, (xx, E), (xx, (J + 1) * (J + 2)), K.paars, lw=1.4)
            a2.text(xx + 0.08, (E + (J + 1) * (J + 2)) / 2, f"{2*(J+1)}", color=K.paars, fontsize=9.5,
                    va="center")
    label(a2, 0.1, 23, r"stap $\Delta E = 2(J+1)\,\hbar^2/2I$", K.paars, fontsize=10)
    a2.set_xlim(-0.1, 7.2)
    a2.set_ylim(-1.2, 25)
    a2.set_axis_off()
    a2.set_title("(b) rotatieniveaus en overgangen", fontsize=11.5, color=K.tekst)
    return kader(fig)


def luchtkolom():
    """(a) Krachtenbalans op een laagje lucht; (b) barometrische formule bij 273 K."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.6, 4.4), gridspec_kw=dict(width_ratios=[0.8, 1.2]))
    schema(fig, a1)
    a1.add_patch(plt.Rectangle((0, 0), 3, 5, fc=K.vlak_blauw, ec="none"))
    a1.add_patch(plt.Rectangle((0.4, 2.0), 2.2, 0.8, fc=K.vlak_accent, ec=K.accent, lw=1.4))
    pijl(a1, (1.5, 1.0), (1.5, 1.95), K.blauw, lw=1.6)
    label(a1, 1.62, 1.25, "$p(h)\\,A$", K.blauw, fontsize=11)
    pijl(a1, (1.5, 3.8), (1.5, 2.85), K.blauw, lw=1.6)
    label(a1, 1.62, 3.4, "$p(h+\\mathrm{d}h)\\,A$", K.blauw, fontsize=11)
    pijl(a1, (0.9, 2.4), (0.9, 1.5), K.rood, lw=1.6)
    label(a1, 0.78, 1.45, "gewicht\n$\\rho g A\\,\\mathrm{d}h$", K.rood, ha="right", va="top", fontsize=10)
    pijl(a1, (3.25, 2.0), (3.25, 2.8), K.zacht, lw=1, stijl="<|-|>")
    label(a1, 3.35, 2.4, "d$h$", K.zacht, va="center", fontsize=10.5)
    pijl(a1, (-0.3, 0), (-0.3, 5), K.as_, lw=1.2)
    label(a1, -0.45, 4.6, "$h$", K.tekst, ha="right", fontsize=11)
    a1.set_xlim(-1.3, 4.0)
    a1.set_ylim(-0.3, 5.3)
    a1.set_title("(a) krachtenbalans", fontsize=11.5, color=K.tekst)

    H = 8.314 * 273 / (0.029 * 9.81) / 1000  # km
    hh = np.linspace(0, 30, 300)
    a2.plot(np.exp(-hh / H), hh, color=K.accent, lw=2.2)
    for naam, z in (("Mont Blanc", 4.808), ("Everest", 8.849)):
        pz = np.exp(-z / H)
        a2.plot(pz, z, "o", color=K.rood, ms=6)
        label(a2, pz + 0.03, z, f"{naam}: {pz:.2f} bar", K.rood, va="center", fontsize=10)
    for k_ in (1, 2):
        a2.plot([0, np.exp(-k_)], [k_ * H, k_ * H], color=K.zacht, lw=0.8, ls=(0, (2, 2)))
        label(a2, 0.01, k_ * H - 0.5, "$p_0/\\mathrm{e}$" if k_ == 1 else "$p_0/\\mathrm{e}^2$", K.zacht,
              fontsize=10, va="top")
    a2.set_xlim(0, 1.05)
    a2.set_ylim(0, 30)
    a2.set_xlabel("druk $p$ (bar), met $p_0$ = 1 bar")
    a2.set_ylabel("hoogte $h$ (km)")
    a2.set_title("(b) druk tegenover hoogte (273 K)", fontsize=11.5, color=K.tekst)
    return kader(fig)


def bezetting_vibratie():
    """Fractie N2-moleculen per vibratieniveau bij 300 K en 2000 K (Boltzmann, harmonisch)."""
    fig, axs = plt.subplots(1, 2, figsize=(8.0, 3.9), sharey=True)
    theta = h * c * 2330e2 / kB
    v = np.arange(0, 5)
    for ax, T, k in ((axs[0], 300, K.blauw), (axs[1], 2000, K.rood)):
        x = np.exp(-theta / T)
        f = (1 - x) * x**v
        ax.bar(v, f, color=k, width=0.6)
        for vi, fi in zip(v, f):
            if fi >= 1e-3:
                t = f"{fi:.3f}"
            elif fi > 1e-12:
                m_, e_ = f"{fi:.1e}".split("e")
                t = f"${m_}\\cdot10^{{{int(e_)}}}$"
            else:
                t = "≈ 0"
            ax.text(vi, fi + 0.02, t, color=k, ha="center", fontsize=9.5)
        ax.set_title(f"{T} K", fontsize=12, color=k)
        ax.set_xticks(v)
        ax.set_xlabel("vibratieniveau $v$")
    axs[0].set_ylabel("fractie van de moleculen")
    axs[0].set_ylim(0, 1.12)
    return kader(fig)



def zonnespectrum_lijnen():
    """Zichtbaar zonlicht met de sterkste Fraunhoferlijnen: kleurband + intensiteit t.o.v. Planck 5800 K."""
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(8.4, 4.8), sharex=True,
                                 gridspec_kw=dict(height_ratios=[0.8, 2.2]))
    lam = np.linspace(380, 780, 2400)
    B = _planck(lam / 1000, 5800)
    B = B / B.max()
    # (golflengte nm, diepte, halve breedte nm, label, soort)
    lijnen = [(393.4, 0.85, 1.2, "Ca", "z"), (396.8, 0.8, 1.0, "", "z"), (410.2, 0.45, 0.5, r"H$_\delta$", "h"),
              (434.0, 0.55, 0.5, r"H$_\gamma$", "h"), (486.1, 0.6, 0.5, r"H$_\beta$", "h"),
              (516.7, 0.45, 0.3, "", "z"), (517.3, 0.45, 0.3, "Mg", "z"), (518.4, 0.5, 0.3, "", "z"),
              (527.0, 0.35, 0.25, "Fe", "z"), (589.0, 0.7, 0.3, "", "z"), (589.6, 0.65, 0.3, "Na", "z"),
              (656.3, 0.7, 0.5, r"H$_\alpha$", "h"), (686.7, 0.5, 0.8, r"O$_2$", "a"),
              (759.4, 0.75, 1.0, r"O$_2$", "a")]
    T = np.ones_like(lam)
    for l0, d, w, _, _ in lijnen:
        T *= 1 - d * np.exp(-0.5 * ((lam - l0) / w) ** 2)
    # kleurband
    kleuren = np.array([_golflengte_kleur(min(x, 749.0)) for x in lam])
    a1.imshow((kleuren * T[:, None])[None, :, :], extent=(380, 780, 0, 1), aspect="auto")
    a1.set_yticks([])
    for s_ in a1.spines.values():
        s_.set_visible(False)
    a2.plot(lam, B * T, color=K.tekst, lw=1.3)
    kl = {"h": K.rood, "z": K.accent, "a": K.blauw}
    for l0, d, w, naam, soort in lijnen:
        if naam:
            y = np.interp(l0, lam, B) + 0.04
            a2.text(l0, y, naam, color=kl[soort], ha="center", va="bottom", fontsize=10.5)
    label(a2, 445, 0.28, "waterstof", K.rood, fontsize=10.5)
    label(a2, 445, 0.18, "andere elementen in de zon", K.accent, fontsize=10.5)
    label(a2, 445, 0.08, "zuurstof in de aardatmosfeer", K.blauw, fontsize=10.5)
    a2.set_xlim(380, 780)
    a2.set_ylim(0, 1.18)
    a2.set_yticks([])
    a2.set_ylabel("intensiteit")
    a2.set_xlabel("golflengte (nm)")
    return kader(fig)


def golfpakket():
    """Superpositie van steeds meer golflengtes: van overal-even-waarschijnlijk naar een gelokaliseerd pakket."""
    fig, axs = plt.subplots(4, 2, figsize=(8.4, 6.4), sharex="col",
                            gridspec_kw=dict(width_ratios=[1, 3.2]))
    fig.get_layout_engine().set(h_pad=0.08, w_pad=0.15)
    x = np.linspace(-30, 30, 3000)
    k0 = 1.0
    gevallen = [(1, 0.0, "1 golflengte"), (3, 0.12, "3 golflengtes"), (11, 0.3, "11 golflengtes"),
                (61, 0.6, "61 golflengtes")]
    for rij, (N, dk, titel) in enumerate(gevallen):
        ak, ax = axs[rij]
        ks = np.linspace(k0 - dk, k0 + dk, N) if N > 1 else np.array([k0])
        w = np.exp(-0.5 * ((ks - k0) / (dk / 2)) ** 2) if N > 3 else np.ones(N)
        w = w / w.sum()
        psi = (w[:, None] * np.exp(1j * ks[:, None] * x[None, :])).sum(0)
        P = np.abs(psi) ** 2
        ak.vlines(ks, 0, w / w.max(), color=K.paars, lw=1.6)
        ak.set_ylim(0, 1.25)
        ak.set_yticks([])
        ak.set_xlim(-0.05, 2.05)
        ak.set_xticks([0, 1, 2], ["0", "$k_0$", "$2k_0$"])
        ax.fill_between(x, P, color=K.oker, alpha=0.35, lw=0)
        ax.plot(x, psi.real, color=K.accent, lw=1.2)
        ax.set_ylim(-1.15, 1.15)
        ax.set_yticks([])
        ax.set_xlim(-30, 30)
        ax.set_xticks([])
        label(ax, -29, 0.85, titel, K.tekst, fontsize=10.5, bbox=achter())
        if rij == 0:
            ak.set_title("welke golflengtes?", fontsize=11, color=K.paars)
            ax.set_title(r"golf (Re $\psi$, petrol) en kans $|\psi|^2$ (oker)", fontsize=11, color=K.tekst)
    axs[3, 0].set_xlabel("golfgetal $k = p/\\hbar$")
    axs[3, 1].set_xlabel("positie $x$")
    return kader(fig)



def doos_continuum():
    """(a) Doos: venster +-10 % rond E_n voor n = 10, 100, 1000, 10^27. (b) Waterstof: niveaus verdichten naar 0, continuum erboven."""
    fig, (ax, aw) = plt.subplots(1, 2, figsize=(9.2, 4.8), gridspec_kw=dict(width_ratios=[2.1, 1]))
    fig.get_layout_engine().set(w_pad=0.3)
    kolommen = [(10, "$n \\approx 10$"), (100, "$n \\approx 100$"), (1000, "$n \\approx 1000$"),
                (None, "knikker\n$n \\approx 10^{27}$")]
    kl = [K.blauw, K.accent, K.groen, K.oker]
    for i, ((n0, titel), k) in enumerate(zip(kolommen, kl)):
        x0, x1 = i + 0.12, i + 0.88
        if n0 is None:
            ax.fill_between([x0, x1], 0.9, 1.1, color=k, alpha=0.35, lw=0)
            aantal = "continu"
        else:
            n = np.arange(int(0.9 * n0) - 2, int(1.1 * n0) + 3)
            r = (n / n0) ** 2
            r = r[(r >= 0.9) & (r <= 1.1)]
            for y in r:
                ax.plot([x0, x1], [y, y], color=k, lw=2.0 if n0 < 1000 else 0.35, solid_capstyle="butt")
            aantal = f"{len(r)} niveau" + ("s" if len(r) != 1 else "")
            if n0 == 10:
                ax.text(i + 0.5, 1.03, "volgende\n21 % hoger", color=k, ha="center", fontsize=9.5)
                ax.text(i + 0.5, 0.935, "vorige\n19 % lager", color=k, ha="center", fontsize=9.5)
        ax.text(i + 0.5, 1.115, titel, color=k, ha="center", va="bottom", fontsize=10.5)
        ax.text(i + 0.5, 0.885, aantal, color=k, ha="center", va="top", fontsize=10)
    ax.set_xlim(0, 4)
    ax.set_ylim(0.85, 1.2)
    ax.set_xticks([])
    ax.set_yticks([0.9, 0.95, 1.0, 1.05, 1.1], ["−10 %", "−5 %", "$E_n$", "+5 %", "+10 %"])
    ax.set_ylabel("energie rond $E_n$")
    ax.spines["bottom"].set_visible(False)
    ax.set_title("(a) deeltje in een doos: $E_n \\propto n^2$", fontsize=11.5, color=K.tekst)

    aw.fill_between([0, 1], 0, 2.2, color=K.rood, alpha=0.22, lw=0)
    aw.text(0.5, 1.1, "continuüm\n(vrij elektron)", color=K.rood, ha="center", va="center", fontsize=10.5)
    for nq in range(1, 60):
        E = -13.6 / nq**2
        aw.plot([0.12, 0.88], [E, E], color=K.blauw, lw=1.8 if nq <= 4 else 0.7, solid_capstyle="butt")
        if nq <= 4:
            aw.text(0.92, E, f"$n$ = {nq}", color=K.blauw, va="center", fontsize=9.5)
    aw.axhline(0, color=K.rood, lw=1.0, ls=(0, (3, 2)))
    aw.text(0.92, 0.05, "$E = 0$", color=K.rood, va="bottom", fontsize=9.5)
    aw.set_xlim(0, 1.25)
    aw.set_ylim(-14.5, 2.2)
    aw.set_xticks([])
    aw.spines["bottom"].set_visible(False)
    aw.set_ylabel("energie (eV)")
    aw.set_title("(b) waterstof: $E_n \\propto -1/n^2$", fontsize=11.5, color=K.tekst)
    return kader(fig)


def mo_n2_o2():
    """MO-diagrammen (valentie) van N2 en O2 naast elkaar, met HOMO en LUMO; volgorde sigma2p/pi2p wisselt."""
    fig, axs = plt.subplots(1, 2, figsize=(9.4, 5.6))
    fig.get_layout_engine().set(w_pad=0.25)

    def niveau(ax, x0, x1, y, n, k):
        if n == 1:
            ax.plot([x0, x1], [y, y], color=k, lw=2.4, solid_capstyle="butt")
            return [(x0 + x1) / 2]
        w = (x1 - x0 - 0.15) / 2
        ax.plot([x0, x0 + w], [y, y], color=k, lw=2.4, solid_capstyle="butt")
        ax.plot([x1 - w, x1], [y, y], color=k, lw=2.4, solid_capstyle="butt")
        return [x0 + w / 2, x1 - w / 2]

    def pijltjes(ax, xm_, y, n):
        for i in range(n):
            dx = -0.09 if n == 2 and i == 0 else (0.09 if n == 2 else 0.0)
            omhoog = (i == 0)
            y0, y1 = (y - 0.22, y + 0.22) if omhoog else (y + 0.22, y - 0.22)
            ax.annotate("", xy=(xm_ + dx, y1), xytext=(xm_ + dx, y0),
                        arrowprops=dict(arrowstyle="-|>", color=K.blauw, lw=1.4, mutation_scale=9,
                                        shrinkA=0, shrinkB=0))

    gevallen = [
        ("N$_2$ (10 valentie-elektronen)", 3, 1,
         [("σ2s", -2.9, 1, 2), ("σ*2s", -1.5, 1, 2), ("π2p", -0.25, 2, 4), ("σ2p", 0.45, 1, 2),
          ("π*2p", 1.5, 2, 0), ("σ*2p", 2.4, 1, 0)], "σ2p", "π*2p", "bindingsorde = (8 − 2)/2 = 3"),
        ("O$_2$ (12 valentie-elektronen)", 4, 2,
         [("σ2s", -3.1, 1, 2), ("σ*2s", -1.7, 1, 2), ("σ2p", -0.55, 1, 2), ("π2p", 0.25, 2, 4),
          ("π*2p", 1.5, 2, 2), ("σ*2p", 2.4, 1, 0)], "π*2p", "σ*2p", "bindingsorde = (8 − 4)/2 = 2"),
    ]
    xa, xb, xm = (0.0, 1.3), (6.0, 7.3), (2.45, 3.75)
    for ax, (titel, n2p, _, mos, homo, lumo, orde) in zip(axs, gevallen):
        schema(fig, ax)
        ax.set_aspect("auto")
        y2s, y2p = -2.2, 0.6
        for xs in (xa, xb):
            c0 = niveau(ax, *xs, y2s, 1, K.tekst)
            pijltjes(ax, c0[0], y2s, 2)
            w = (xs[1] - xs[0]) / 3
            vul = [2, 1, 1] if n2p == 4 else [1, 1, 1]
            for j in range(3):
                xx = (xs[0] + j * w + 0.04, xs[0] + (j + 1) * w - 0.04)
                ax.plot(xx, [y2p, y2p], color=K.tekst, lw=2.4, solid_capstyle="butt")
                pijltjes(ax, (xx[0] + xx[1]) / 2, y2p, vul[j])
            label(ax, (xs[0] + xs[1]) / 2, y2s - 0.45, "2$s$", K.zacht, ha="center", va="top", fontsize=10)
            label(ax, (xs[0] + xs[1]) / 2, y2p - 0.42, "2$p$", K.zacht, ha="center", va="top", fontsize=10)
        for naam, y, n, e in mos:
            k = K.rood if "*" in naam else K.accent
            xs = niveau(ax, *xm, y, n, k)
            if n == 1:
                pijltjes(ax, xs[0], y, e)
            elif e == 2 and naam == "π*2p":
                for x in xs:
                    pijltjes(ax, x, y, 1)
            else:
                for x in xs:
                    pijltjes(ax, x, y, e // 2)
            tekst = naam
            if naam == homo:
                tekst += "  ← HOMO"
            if naam == lumo:
                tekst += "  ← LUMO"
            label(ax, xm[1] + 0.12, y, tekst, K.paars if naam in (homo, lumo) else k, va="center",
                  fontsize=10.5, zorder=5,
                  bbox=dict(boxstyle="square,pad=0.15", fc=K.achtergrond, ec="none"))
            ys_at = y2s if "2s" in naam else y2p
            ax.plot([xa[1], xm[0]], [ys_at, y], color=K.zacht, lw=0.8, ls=(0, (3, 3)))
            ax.plot([xb[0], xm[1]], [ys_at, y], color=K.zacht, lw=0.8, ls=(0, (3, 3)))
        ax.set_title(titel, fontsize=12, color=K.tekst)
        label(ax, 3.65, -3.95, orde, K.paars, ha="center", fontsize=11,
              bbox=dict(boxstyle="round,pad=0.35", fc=K.vlak_paars, ec="none"))
        ax.set_xlim(-0.5, 7.6)
        ax.set_ylim(-4.4, 3.0)
    pijl(axs[0], (-0.35, -3.4), (-0.35, 2.7), K.as_, lw=1.2)
    label(axs[0], -0.48, -0.3, "energie", K.tekst, rotation=90, ha="right", va="center", fontsize=10.5)
    return kader(fig)
