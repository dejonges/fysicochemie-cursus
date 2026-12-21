"""Figuren hoofdstuk 9 – Chemische kinetiek."""
import numpy as np

from huisstijl import K, figuur, kader, label, pijl, achter, schema  # noqa: F401

_R = 8.314


def ordes():
    """[A](t) voor nulde, eerste en tweede orde met dezelfde beginsnelheid."""
    fig, ax = figuur(6.4, 4.2)
    t = np.linspace(0, 10, 300)
    A0, r0 = 1.0, 0.2
    nul = np.clip(A0 - r0 * t, 0, None)
    een = A0 * np.exp(-r0 / A0 * t)
    twee = 1 / (1 / A0 + r0 / A0**2 * t)
    ax.plot(t, nul, color=K.rood, lw=2.4)
    ax.plot(t, een, color=K.accent, lw=2.4)
    ax.plot(t, twee, color=K.oker, lw=2.4)
    label(ax, 5.2, 0.04, "nulde orde (rechte)", K.rood, fontsize=10.5)
    label(ax, 6.2, 0.13, "eerste orde (exponentieel)", K.accent, fontsize=10.5)
    label(ax, 6.2, 0.47, "tweede orde (traag staartje)", K.oker, fontsize=10.5)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 1.05)
    ax.set_xlabel("tijd (willekeurige eenheid)")
    ax.set_ylabel("$[A]/[A]_0$")
    return kader(fig)


def arrhenius():
    """Arrheniusgrafiek: ln k tegen 1/T voor een lage en een hoge activeringsenergie."""
    fig, ax = figuur(6.4, 4.2)
    T1, k1, T2, k2 = 300, 1.5e-3, 350, 6.0e-2
    Ea = -_R * np.log(k2 / k1) / (1 / T2 - 1 / T1)
    lnA = np.log(k1) + Ea / (_R * T1)
    x = np.linspace(2.7e-3, 3.45e-3, 50)
    ax.plot(x * 1e3, lnA - Ea / _R * x, color=K.accent, lw=2.4)
    ax.plot([1e3 / T1, 1e3 / T2], [np.log(k1), np.log(k2)], "o", color=K.accent, ms=7)
    # steilere rechte, Ea = 150 kJ/mol, zelfde k bij 350 K
    Eb = 150e3
    lnAb = np.log(k2) + Eb / (_R * T2)
    ax.plot(x * 1e3, lnAb - Eb / _R * x, color=K.rood, lw=2.0, ls=(0, (5, 3)))
    label(ax, 3.05, -2.2, f"$E_a$ = {Ea / 1e3:.0f} kJ/mol\nhelling $-E_a/R$", K.accent, fontsize=10.5)
    label(ax, 2.72, -9.5, "$E_a$ = 150 kJ/mol:\nveel gevoeliger voor $T$", K.rood, fontsize=10.5)
    ax.set_xlabel("$1000/T$ (K$^{-1}$)")
    ax.set_ylabel("$\\ln k$")
    ax.set_xlim(2.7, 3.45)
    ax.set_ylim(-14, 1)
    return kader(fig)


def reactiecoordinaat():
    """Energieprofiel met en zonder katalysator."""
    fig, ax = figuur(6.4, 4.2)
    x = np.linspace(0, 1, 400)
    E_r, E_p = 0.0, -0.6
    basis = E_r + (E_p - E_r) * (1 / (1 + np.exp(-(x - 0.5) * 14)))
    onkat = basis + 1.6 * np.exp(-((x - 0.5) / 0.11) ** 2)
    kat = basis + 0.75 * np.exp(-((x - 0.36) / 0.08) ** 2) + 0.55 * np.exp(-((x - 0.66) / 0.08) ** 2) \
        - 0.25 * np.exp(-((x - 0.51) / 0.06) ** 2)
    ax.plot(x, onkat, color=K.rood, lw=2.4)
    ax.plot(x, kat, color=K.accent, lw=2.4)
    ax.annotate("", xy=(0.5, onkat.max()), xytext=(0.5, 0), arrowprops=dict(arrowstyle="<->", color=K.rood, lw=1.2))
    label(ax, 0.56, 0.95, "$E_{a,\\mathrm{onkat}}$", K.rood, fontsize=11)
    ax.annotate("", xy=(0.36, kat[np.argmin(abs(x - 0.36))]), xytext=(0.36, 0),
                arrowprops=dict(arrowstyle="<->", color=K.accent, lw=1.2))
    label(ax, 0.16, 0.45, "$E_{a,\\mathrm{kat}}$", K.accent, fontsize=11)
    ax.axhline(0, xmin=0, xmax=0.25, color=K.zacht, lw=1, ls=":")
    ax.annotate("", xy=(0.92, E_p), xytext=(0.92, 0), arrowprops=dict(arrowstyle="<->", color=K.zacht, lw=1.2))
    label(ax, 0.80, -0.30, "$\\Delta_rH$", K.zacht, fontsize=11)
    label(ax, 0.02, 0.08, "reagentia", K.tekst, fontsize=10.5)
    label(ax, 0.80, -0.72, "producten", K.tekst, fontsize=10.5)
    label(ax, 0.30, -0.45, "geadsorbeerd\nintermediair", K.accent, fontsize=9.5, ha="center")
    pijl(ax, (0.36, -0.40), (0.49, -0.50), K.accent, 1.0)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel("reactieco\u00f6rdinaat")
    ax.set_ylabel("energie")
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.85, 1.8)
    return kader(fig)


def serie_reactie():
    """A -> B -> C: concentratieverloop en optimum voor het tussenproduct."""
    fig, ax = figuur(6.4, 4.2)
    k1, k2 = 0.10, 0.05
    t = np.linspace(0, 80, 400)
    A = np.exp(-k1 * t)
    B = k1 / (k2 - k1) * (np.exp(-k1 * t) - np.exp(-k2 * t))
    C = 1 - A - B
    ax.plot(t, A, color=K.blauw, lw=2.4)
    ax.plot(t, B, color=K.accent, lw=2.4)
    ax.plot(t, C, color=K.rood, lw=2.4)
    tm = np.log(k2 / k1) / (k2 - k1)
    Bm = (k1 / k2) ** (k2 / (k2 - k1))
    ax.plot(tm, Bm, "o", color=K.accent, ms=7)
    ax.plot([tm, tm], [0, Bm], color=K.accent, lw=1, ls=":")
    label(ax, 20, 0.58, f"maximum: $t$ = {tm:.1f} min,\n$[B]/[A]_0$ = {Bm:.2f}", K.accent, fontsize=10.5)
    label(ax, 3, 0.86, "A", K.blauw, fontsize=12)
    label(ax, 55, 0.25, "B (gewenst)", K.accent, fontsize=11)
    label(ax, 55, 0.80, "C (ongewenst)", K.rood, fontsize=11)
    ax.set_xlim(0, 80)
    ax.set_ylim(0, 1.05)
    ax.set_xlabel("tijd (min)")
    ax.set_ylabel("concentratie / $[A]_0$")
    return kader(fig)


def _eo_warmte(T):
    """Warmteproductie (relatief) van de EO-reactor: 105 k1 + 1323 k2, S = 0.85 bij 250 °C."""
    T0 = 523.15
    k1 = np.exp(-60e3 / _R * (1 / T - 1 / T0))
    k2 = (0.15 / 0.85) * np.exp(-80e3 / _R * (1 / T - 1 / T0))
    return (105 * k1 + 1323 * k2) / (105 + 1323 * 0.15 / 0.85)


def _eo_krit(UA):
    """Kritische koelmiddeltemperatuur (K) en raakpunt voor een gegeven UA (relatief per K)."""
    T = np.linspace(480, 650, 20001)
    q = _eo_warmte(T)
    dq = np.gradient(q, T)
    i = np.argmin(abs(dq - UA))
    return T[i] - q[i] / UA, T[i], q[i]


def semenov():
    """Semenovdiagram van de EO-reactor: warmteproductie tegen warmteafvoer."""
    fig, ax = figuur(6.6, 4.4)
    # UA zo gekozen dat de kritische koelwatertemperatuur 262 °C is
    lo, hi = 1e-3, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if _eo_krit(mid)[0] - 273.15 > 262:
            hi = mid
        else:
            lo = mid
    UA = mid
    Tc_k, T_r, q_r = _eo_krit(UA)
    t = np.linspace(240, 320, 400)
    T = t + 273.15
    q = _eo_warmte(T)
    ax.plot(t, q, color=K.rood, lw=2.6)
    label(ax, 300, 7.2, "warmteproductie\n(exponentieel)", K.rood, fontsize=10.5, ha="right")
    for tc, kl, ls in [(250.0, K.accent, "-"), (Tc_k - 273.15, K.oker, (0, (5, 3))), (266.0, K.paars, "-")]:
        ax.plot(t, UA * (T - (tc + 273.15)), color=kl, lw=1.8, ls=ls)
    # stabiel werkpunt bij 250 °C
    d = q - UA * (T - 523.15)
    j = np.where(np.diff(np.sign(d)) != 0)[0][0]
    ax.plot(t[j], q[j], "o", color=K.accent, ms=7, zorder=5)
    ax.plot(T_r - 273.15, q_r, "o", color=K.oker, ms=7, zorder=5)
    label(ax, t[j] + 2.0, q[j] - 0.25, f"werkpunt {t[j]:.0f} °C", K.accent, fontsize=10, va="top")
    label(ax, T_r - 273.15 - 1.0, q_r + 0.1, f"raakpunt {T_r - 273.15:.0f} °C", K.oker, fontsize=10,
          ha="right", va="bottom")
    label(ax, 318, 1.6, "koelwater 250 °C: stabiel", K.accent, fontsize=10, ha="right")
    label(ax, 318, 0.95, f"koelwater {Tc_k - 273.15:.0f} °C: kritisch", K.oker, fontsize=10, ha="right")
    label(ax, 318, 0.3, "koelwater 266 °C: runaway", K.paars, fontsize=10, ha="right")
    ax.set_xlim(240, 320)
    ax.set_ylim(0, 8)
    ax.set_xlabel("reactortemperatuur $T$ (°C)")
    ax.set_ylabel("warmtestroom (relatief)")
    return kader(fig)

def lh_er():
    """Snelheid tegen p_A volgens Langmuir-Hinshelwood en Eley-Rideal."""
    fig, ax = figuur(6.4, 4.2)
    p = np.linspace(0, 20, 400)
    KA, KB, pB = 1.0, 1.0, 1.0
    lh = KA * KB * p * pB / (1 + KA * p + KB * pB) ** 2
    er = KA * p * pB / (1 + KA * p)
    ax.plot(p, lh / lh.max(), color=K.accent, lw=2.4)
    ax.plot(p, er / er.max(), color=K.rood, lw=2.4)
    label(ax, 6, 0.48, "Langmuir–Hinshelwood:\nmaximum, daarna daling", K.accent, fontsize=10.5)
    label(ax, 8, 1.0, "Eley–Rideal: plateau", K.rood, fontsize=10.5)
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 1.15)
    ax.set_xlabel("partiële druk $p_A$ (bar, bij vaste $p_B$)")
    ax.set_ylabel("snelheid (genormaliseerd)")
    return kader(fig)


# ------------------------------------------------------------ Lindemann
def lindemann():
    """k_eff = k1 k2 [A] / (k_-1 [A] + k2): overgang van tweede naar eerste orde."""
    fig, ax = figuur(6.4, 4.4)
    A = np.logspace(-4, 2, 300)
    k1, km1, k2 = 1.0, 1.0, 0.01
    keff = k1 * k2 * A / (km1 * A + k2)
    kinf = k1 * k2 / km1
    ax.loglog(A, keff, color=K.accent, lw=2.4)
    ax.loglog(A, k1 * A, color=K.blauw, ls="--", lw=1.3)
    ax.axhline(kinf, color=K.rood, ls="--", lw=1.3)
    label(ax, 1.5e-3, 2.5e-5, "lage druk: $k_\\mathrm{eff} \\approx k_1[A]$\n(tweede orde)", K.blauw, fontsize=11)
    label(ax, 1.5, 1.4e-2, "hoge druk: $k_\\mathrm{eff} \\approx k_1k_2/k_{-1}$\n(eerste orde)", K.rood, fontsize=11)
    ax.set_xlim(1e-4, 1e2)
    ax.set_ylim(1e-5, 1e-1)
    ax.set_xlabel("concentratie $[A]$ (of druk), willekeurige eenheden")
    ax.set_ylabel("$k_\\mathrm{eff} = r/[A]$")
    return kader(fig)


# ------------------------------------------- vijf stappen heterogene katalyse
def katalyse_stappen():
    """Gasfase - grenslaag - porie met actief oppervlak; stappen 1 t.e.m. 5."""
    from matplotlib.patches import Rectangle, Circle
    fig, ax = figuur(7.6, 3.6)
    ax.set_axis_off()
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 7)
    ax.set_aspect("equal")
    # katalysatorkorrel (rechts) met porie
    ax.add_patch(Rectangle((8.5, 0.3), 7.2, 6.4, facecolor=K.vlak_grijs, edgecolor=K.as_, lw=1.4))
    ax.add_patch(Rectangle((8.5, 2.6), 6.4, 1.8, facecolor=K.achtergrond, edgecolor=K.as_, lw=1.2))
    for x in np.arange(9.3, 14.6, 0.9):  # actieve plaatsen op de poriewand
        ax.plot(x, 2.6, "s", color=K.oker, ms=6)
    label(ax, 12.1, 6.0, "poreuze katalysatorkorrel", K.zacht, ha="center", fontsize=11)
    label(ax, 3.0, 6.0, "gasfase", K.zacht, ha="center", fontsize=11)
    # reagens en product
    ax.add_patch(Circle((1.4, 3.9), 0.32, color=K.blauw))
    label(ax, 1.4, 4.45, "A", K.blauw, ha="center", fontsize=12)
    ax.add_patch(Circle((1.4, 2.2), 0.32, color=K.rood))
    label(ax, 1.4, 1.35, "P", K.rood, ha="center", fontsize=12)
    stap = dict(fontsize=11.5, fontweight="bold", ha="center", va="center", bbox=achter())
    pijl(ax, (1.9, 3.9), (10.3, 3.9), K.blauw, lw=1.8)
    label(ax, 5.4, 3.9, "1 diffusie", K.blauw, **stap)
    pijl(ax, (10.6, 3.6), (10.6, 2.85), K.blauw, lw=1.8)
    label(ax, 10.6, 4.85, "2 adsorptie", K.blauw, fontsize=11.5, fontweight="bold", ha="center")
    pijl(ax, (11.0, 2.95), (12.3, 2.95), K.oker, lw=1.8)
    label(ax, 11.7, 1.6, "3 reactie\naan oppervlak", K.oker, fontsize=11, fontweight="bold", ha="center")
    pijl(ax, (12.8, 2.85), (12.8, 3.5), K.rood, lw=1.8)
    label(ax, 13.9, 4.85, "4 desorptie", K.rood, fontsize=11.5, fontweight="bold", ha="center")
    ax.plot([12.8, 8.0], [3.5, 3.5], color=K.rood, lw=1.8)
    pijl(ax, (8.0, 3.5), (1.9, 2.2), K.rood, lw=1.8)
    label(ax, 5.0, 2.75, "5 diffusie terug", K.rood, **stap)
    return kader(fig)


# ------------------------------------------------------- de EO-fabriek
def eo_fabriek():
    """Vereenvoudigde lus van een ethyleenoxidefabriek."""
    import matplotlib.pyplot as plt
    fig, ax = figuur(9.6, 4.6)
    schema(fig, ax)

    def blok(x, y, w, h, tekst, k, fs=10):
        ax.add_patch(plt.Rectangle((x, y), w, h, fc=K.achtergrond, ec=k, lw=1.8, zorder=2))
        label(ax, x + w / 2, y + h / 2, tekst, k, ha="center", va="center", fontsize=fs, zorder=3)

    k = K.zacht
    # verse ethyleen en zuurstof
    pijl(ax, (-0.1, 1.95), (0.9, 1.95), k, lw=2)
    label(ax, -0.1, 2.07, "ethyleen", K.tekst, va="bottom", fontsize=9.5)
    pijl(ax, (-0.1, 1.25), (0.9, 1.25), k, lw=2)
    label(ax, -0.1, 1.13, "zuurstof", K.tekst, va="top", fontsize=9.5)
    blok(0.9, 1.0, 1.3, 1.2, "mengen\n30 % C$_2$H$_4$\n8 % O$_2$\n20 bar", K.tekst, fs=9.5)
    pijl(ax, (2.2, 1.6), (3.0, 1.6), k, lw=2)
    # reactor: buizen met zilverkatalysator in kokend water
    ax.add_patch(plt.Rectangle((3.0, 0.3), 1.6, 2.6, fc=K.vlak_blauw, ec=K.blauw, lw=1.8, zorder=2))
    for xx in np.linspace(3.25, 4.35, 5):
        ax.add_patch(plt.Rectangle((xx - 0.07, 0.45), 0.14, 2.3, fc=K.vlak_rood, ec=K.rood, lw=1.0, zorder=3))
    label(ax, 3.8, 3.0, "reactor\nAg, 230–270 °C", K.rood, ha="center", va="bottom", fontsize=10)
    pijl(ax, (2.55, 0.55), (3.0, 0.55), K.blauw, lw=1.6)
    label(ax, 2.5, 0.55, "water", K.blauw, ha="right", va="center", fontsize=9.5)
    pijl(ax, (4.6, 2.75), (5.1, 2.75), K.blauw, lw=1.6)
    label(ax, 5.15, 2.75, "stoom", K.blauw, va="center", fontsize=9.5)
    # reactor -> absorber
    pijl(ax, (4.6, 1.6), (5.6, 1.6), k, lw=2)
    label(ax, 5.1, 1.45, "1–2 %\nC$_2$H$_4$O", K.tekst, ha="center", va="top", fontsize=9)
    blok(5.6, 0.9, 1.3, 1.4, "absorber:\nEO lost op\nin water", K.blauw)
    pijl(ax, (6.25, 0.9), (6.25, 0.1), K.groen, lw=2.4)
    label(ax, 6.37, 0.25, "ethyleenoxide\nnaar zuivering", K.groen, va="center", fontsize=9.5)
    pijl(ax, (6.9, 1.6), (7.5, 1.6), k, lw=2)
    blok(7.5, 1.0, 1.3, 1.2, "CO$_2$\nverwijderen", K.oker)
    pijl(ax, (8.15, 1.0), (8.15, 0.3), K.oker, lw=1.8)
    label(ax, 8.27, 0.4, "CO$_2$", K.oker, va="center", fontsize=9.5)
    # recycle
    ax.plot([8.15, 8.15, 1.55, 1.55], [2.2, 3.9, 3.9, 2.2], color=K.accent, lw=1.8, zorder=1)
    pijl(ax, (1.55, 2.6), (1.55, 2.25), K.accent, lw=1.8)
    label(ax, 4.85, 4.0, "recycle: per doorgang reageert maar ongeveer 10 % van het ethyleen", K.accent,
          ha="center", va="bottom", fontsize=10)
    ax.set_xlim(-0.2, 9.4)
    ax.set_ylim(-0.1, 4.5)
    return kader(fig)


# ------------------------------------------------ orde uit lineaire grafiek
def ordes_lineair():
    """N2O5 bij 298 K: [A], ln[A] en 1/[A] tegen de tijd. Enkel ln[A] is een rechte."""
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 3, figsize=(9.6, 3.4))
    k = 3.38e-5 * 3600  # 1/h
    tm = np.arange(0, 11, 2)
    cm = 0.0200 * np.exp(-k * tm)
    t = np.linspace(0, 10, 200)
    gegevens = [
        (cm * 1e3, "$[A]$ (mmol/l)", "nulde orde?\ngeen rechte", K.rood),
        (np.log(cm), "$\\ln([A]$ in mol/l$)$", "eerste orde:\nrechte", K.accent),
        (1 / cm, "$1/[A]$ (l/mol)", "tweede orde?\ngeen rechte", K.oker),
    ]
    for ax, (y, naam, tekst, kl) in zip(axs, gegevens):
        ax.plot(tm, y, "o", color=kl, ms=6, zorder=5)
        a, b = np.polyfit(tm, y, 1)
        ax.plot(t, a * t + b, color=K.zacht, lw=1.2, ls=(0, (4, 3)))
        ax.set_xlabel("tijd (h)")
        ax.set_ylabel(naam)
        ax.set_xlim(0, 10.5)
        label(ax, 0.5 if kl != K.oker else 0.4, 0.9, tekst, kl, transform=ax.transAxes, fontsize=10,
              va="top", ha="left" if kl == K.oker else "left")
    axs[0].texts[0].set_position((0.42, 0.93))
    axs[1].texts[0].set_position((0.42, 0.93))
    axs[2].texts[0].set_position((0.05, 0.93))
    return kader(fig)


# ------------------------------------------------------- energieprofiel
def energieprofiel():
    """Energie langs de reactieco\u00f6rdinaat: overgangstoestand, E_a heen en terug, ΔrH."""
    fig, ax = figuur(6.4, 4.3)
    x = np.linspace(0, 1, 400)
    E_r, E_p, top = 0.0, -0.7, 1.2
    basis = E_r + (E_p - E_r) / (1 + np.exp(-(x - 0.5) * 14))
    E = basis + (top - (E_r + E_p) / 2) * np.exp(-((x - 0.5) / 0.12) ** 2)
    ax.plot(x, E, color=K.accent, lw=2.6)
    Emax = E.max()
    xm = x[np.argmax(E)]
    ax.plot([0.0, 0.3], [E_r, E_r], color=K.zacht, lw=1, ls=":")
    ax.plot([0.7, 1.0], [E_p, E_p], color=K.zacht, lw=1, ls=":")
    ax.plot([0.12, 0.88], [Emax, Emax], color=K.zacht, lw=1, ls=":")
    ax.annotate("", xy=(0.15, Emax), xytext=(0.15, E_r), arrowprops=dict(arrowstyle="<->", color=K.blauw, lw=1.4))
    label(ax, 0.17, 0.55, "$E_{a,\\mathrm{heen}}$", K.blauw, fontsize=11.5)
    ax.annotate("", xy=(0.85, Emax), xytext=(0.85, E_p), arrowprops=dict(arrowstyle="<->", color=K.rood, lw=1.4))
    label(ax, 0.835, 0.35, "$E_{a,\\mathrm{terug}}$", K.rood, fontsize=11.5, ha="right")
    ax.annotate("", xy=(0.95, E_p), xytext=(0.95, E_r), arrowprops=dict(arrowstyle="<->", color=K.zacht, lw=1.4))
    label(ax, 0.965, -0.35, "$\\Delta_rH$", K.zacht, fontsize=11.5)
    ax.plot([0.88, 1.0], [E_r, E_r], color=K.zacht, lw=1, ls=":")
    label(ax, xm, Emax + 0.06, "overgangstoestand", K.tekst, fontsize=10.5, ha="center", va="bottom")
    label(ax, 0.02, E_r - 0.08, "reagentia", K.tekst, fontsize=10.5, va="top")
    label(ax, 0.70, E_p - 0.08, "producten", K.tekst, fontsize=10.5, va="top")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel("reactieco\u00f6rdinaat")
    ax.set_ylabel("energie")
    ax.set_xlim(0, 1.05)
    ax.set_ylim(-0.95, 1.55)
    return kader(fig)


# ------------------------------------------------------ botsingscilinder
def botsingscilinder():
    """Een molecule veegt een cilinder met doorsnede σ = πd² en lengte v̄_rel per seconde."""
    from matplotlib.patches import Circle, Ellipse
    fig, ax = figuur(7.6, 3.2)
    schema(fig, ax)
    d = 1.0
    L = 7.0
    # cilinder (mantel en eindvlakken)
    ax.add_patch(Ellipse((0.8, 0), 0.6, 2 * d, fc=K.vlak_accent, ec=K.accent, lw=1.4, zorder=1))
    ax.fill_between([0.8, 0.8 + L], [-d, -d], [d, d], color=K.vlak_accent, lw=0, zorder=0)
    ax.plot([0.8, 0.8 + L], [d, d], color=K.accent, lw=1.4)
    ax.plot([0.8, 0.8 + L], [-d, -d], color=K.accent, lw=1.4)
    ax.add_patch(Ellipse((0.8 + L, 0), 0.6, 2 * d, fc=K.vlak_accent, ec=K.accent, lw=1.4, ls="--", zorder=1))
    # bewegende molecule
    ax.add_patch(Circle((0.8, 0), d / 2, color=K.blauw, zorder=4))
    pijl(ax, (1.4, 0), (3.0, 0), K.blauw, lw=2)
    # andere moleculen: middelpunt binnen de cilinder -> botsing
    for (x, y, raak) in [(2.6, 0.55, True), (4.6, -0.7, True), (6.1, 0.25, True), (3.7, 1.55, False),
                         (5.3, 1.6, False), (7.2, -1.5, False)]:
        ax.add_patch(Circle((x, y), d / 2, fc=K.rood if raak else K.vlak_grijs,
                            ec=K.rood if raak else K.zacht, lw=1.2, zorder=3))
    # maatpijlen
    ax.annotate("", xy=(-0.35, d), xytext=(-0.35, -d), arrowprops=dict(arrowstyle="<->", color=K.tekst, lw=1.2))
    label(ax, -0.5, 0, "$2d$", K.tekst, fontsize=11.5, ha="right", va="center")
    ax.annotate("", xy=(0.8 + L, -1.45), xytext=(0.8, -1.45), arrowprops=dict(arrowstyle="<->", color=K.tekst, lw=1.2))
    label(ax, 0.8 + L / 2, -1.6, "$\\bar v_\\mathrm{rel}$ × 1 s", K.tekst, fontsize=11, ha="center", va="top")
    label(ax, 8.3, 0.0, "doorsnede\n$\\sigma = \\pi d^2$", K.accent, fontsize=11, va="center")
    ax.set_xlim(-1.2, 10.0)
    ax.set_ylim(-2.2, 2.1)
    return kader(fig)


# --------------------------------------------- fractie botsingen boven E_a
def boltzmann_fractie():
    """Fractie botsingen met energie boven E: exp(-E/RT), logaritmische as, bij 300 K en 523 K."""
    fig, ax = figuur(6.4, 4.3)
    E = np.linspace(0, 100, 300)
    for T, kl, tekst in [(300, K.blauw, "300 K"), (523, K.rood, "523 K (250 °C)")]:
        f = np.exp(-E * 1e3 / (_R * T))
        ax.semilogy(E, f, color=kl, lw=2.4)
        fe = np.exp(-60e3 / (_R * T))
        ax.plot(60, fe, "o", color=kl, ms=7, zorder=5)
        m, e = f"{fe:.1e}".split("e")
        label(ax, 62, fe * 1.6, f"{m} × 10$^{{{int(e)}}}$", kl, fontsize=10.5, va="bottom")
    label(ax, 30, 2e-9, "300 K", K.blauw, fontsize=11)
    label(ax, 75, 1e-6, "523 K", K.rood, fontsize=11)
    ax.axvline(60, color=K.zacht, lw=1, ls=":")
    label(ax, 59, 3e-15, "$E_a$ = 60 kJ/mol", K.zacht, fontsize=10.5, ha="right")
    ax.set_xlim(0, 100)
    ax.set_ylim(1e-16, 2)
    ax.set_xlabel("botsingsenergie $E$ (kJ/mol)")
    ax.set_ylabel("fractie botsingen met meer dan $E$")
    return kader(fig)


# ------------------------------------------------- relaxatie naar evenwicht
def relaxatie():
    """A <=> B met k1 = 0.3/min en k-1 = 0.1/min: beide naderen exponentieel het evenwicht."""
    fig, ax = figuur(6.4, 4.2)
    k1, km1 = 0.3, 0.1
    t = np.linspace(0, 20, 300)
    Aeq = km1 / (k1 + km1)
    A = Aeq + (1 - Aeq) * np.exp(-(k1 + km1) * t)
    ax.plot(t, A, color=K.blauw, lw=2.4)
    ax.plot(t, 1 - A, color=K.rood, lw=2.4)
    ax.axhline(Aeq, color=K.blauw, lw=1, ls=":")
    ax.axhline(1 - Aeq, color=K.rood, lw=1, ls=":")
    tau = 1 / (k1 + km1)
    ax.axvline(tau, color=K.zacht, lw=1, ls=(0, (4, 3)))
    label(ax, tau + 0.3, 0.03, "$t = 1/(k_1 + k_{-1})$ = 2.5 min", K.zacht, fontsize=10)
    label(ax, 0.6, 0.93, "$[A]$", K.blauw, fontsize=12)
    label(ax, 0.6, 0.12, "$[B]$", K.rood, fontsize=12)
    label(ax, 19.5, 0.77, "$[B]_\\mathrm{eq}$: $K = k_1/k_{-1} = 3$", K.rood, fontsize=10.5, ha="right", va="bottom")
    label(ax, 19.5, 0.27, "$[A]_\\mathrm{eq}$", K.blauw, fontsize=10.5, ha="right", va="bottom")
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 1.05)
    ax.set_xlabel("tijd (min)")
    ax.set_ylabel("concentratie / $[A]_0$")
    return kader(fig)


# -------------------------------------------------- selectiviteit EO
def eo_selectiviteit():
    """EO: selectiviteit, relatieve snelheid en warmte per mol ethyleen tegen de temperatuur."""
    import matplotlib.pyplot as plt
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.6, 3.8))
    T0 = 523.15
    r = (1 / 0.85 - 1) * np.exp(20e3 / (_R * T0))
    t = np.linspace(200, 300, 200)
    T = t + 273.15
    S = 1 / (1 + r * np.exp(-20e3 / (_R * T)))
    q = S * 105 + (1 - S) * 1323
    k1 = np.exp(-60e3 / _R * (1 / T - 1 / T0))
    for ax in (a1, a2):
        ax.axvspan(230, 270, color=K.vlak_accent, lw=0)
        ax.set_xlim(200, 300)
        ax.set_xlabel("temperatuur (°C)")
    a1.plot(t, 100 * S, color=K.accent, lw=2.6)
    a1.set_ylabel("selectiviteit $S$ (%)")
    a1.set_ylim(70, 95)
    label(a1, 250, 71.5, "werkgebied", K.accent, fontsize=10, ha="center")
    a1b = a1
    a1b.plot(250, 85, "o", color=K.accent, ms=6)
    label(a1, 253, 86, "85 % bij 250 °C", K.accent, fontsize=10)
    a2.plot(t, q, color=K.rood, lw=2.6)
    a2.set_ylabel("warmte per mol omgezet C$_2$H$_4$ (kJ)")
    a2.set_ylim(150, 450)
    label(a2, 205, 400, "meer verbranding:\nmeer warmte", K.rood, fontsize=10)
    a2.plot(250, 288, "o", color=K.rood, ms=6)
    label(a2, 253, 270, "288 kJ", K.rood, fontsize=10, va="top")
    return kader(fig)


# ------------------------------------------------------------ Langmuir
def langmuir():
    """Langmuir-isotherme θ = Kp/(1+Kp) voor drie waarden van K."""
    fig, ax = figuur(6.4, 4.2)
    p = np.linspace(0, 10, 300)
    for Kw, kl, x in [(5.0, K.rood, 1.3), (1.0, K.accent, 4.2), (0.2, K.blauw, 6.5)]:
        th = Kw * p / (1 + Kw * p)
        ax.plot(p, th, color=kl, lw=2.4)
        label(ax, x, Kw * x / (1 + Kw * x) + 0.03, f"$K$ = {Kw:g} bar$^{{-1}}$", kl, fontsize=10.5, va="bottom")
    ax.axhline(1, color=K.zacht, lw=1, ls=":")
    label(ax, 9.9, 0.97, "volledig bedekt", K.zacht, fontsize=10, ha="right", va="top")
    ax.plot(1.0, 0.5, "o", color=K.accent, ms=6)
    label(ax, 1.15, 0.43, "$\\theta = 1/2$ bij $p = 1/K$", K.accent, fontsize=10)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 1.1)
    ax.set_xlabel("druk $p$ (bar)")
    ax.set_ylabel("bedekkingsgraad $\\theta$")
    return kader(fig)


# --------------------------------------------------------------- Tafel
def tafel():
    """Tafelgrafiek: overspanning tegen log i voor de elektroden van de PEM-elektrolyser (80 °C)."""
    fig, ax = figuur(6.4, 4.3)
    logi = np.linspace(-7, 0.5, 300)
    for (b, i0, kl, ls, tekst, pos) in [
        (0.05, 1e-6, K.rood, "-", "anode (O$_2$), $i_0 = 10^{-6}$", (-6.9, 0.33)),
        (0.05, 1e-5, K.oker, (0, (5, 3)), "betere anode, $i_0 = 10^{-5}$", (-3.4, 0.05)),
        (0.03, 1e-3, K.blauw, "-", "kathode (H$_2$, Pt), $i_0 = 10^{-3}$", (-2.9, -0.035)),
    ]:
        m = logi >= np.log10(i0)
        ax.plot(logi[m], b * (logi[m] - np.log10(i0)), color=kl, lw=2.4, ls=ls)
        ax.plot(np.log10(i0), 0, "o", color=kl, ms=6)
        label(ax, *pos, tekst, kl, fontsize=10)
    x2 = np.log10(2.0)
    ax.axvline(x2, color=K.zacht, lw=1, ls=":")
    label(ax, x2 - 0.08, 0.40, "2 A/cm$^2$", K.zacht, fontsize=10, ha="right")
    ya, yb = 0.05 * (x2 + 6), 0.05 * (x2 + 5)
    ax.annotate("", xy=(x2 + 0.12, yb), xytext=(x2 + 0.12, ya), arrowprops=dict(arrowstyle="<->", color=K.oker, lw=1.2))
    label(ax, x2 + 0.16, (ya + yb) / 2, "50 mV", K.oker, fontsize=10, va="center")
    # hellingsdriehoek
    ax.plot([-2, -1, -1], [0.2, 0.2, 0.25], color=K.rood, lw=1)
    label(ax, -2.4, 0.29, "helling $b$ = 50 mV\nper decade", K.rood, fontsize=9.5, va="bottom")
    ax.set_xlim(-7, 0.9)
    ax.set_ylim(-0.06, 0.45)
    ax.set_xlabel("$\\log_{10}\\,i$ ($i$ in A/cm$^2$)")
    ax.set_ylabel("overspanning $\\eta$ (V)")
    return kader(fig)


# --------------------------------------- evenwicht en temperatuur: exo en endo
def evenwicht_arrhenius():
    """ln k heen en terug tegen 1/T, voor een exotherme en een endotherme reactie.
    De verticale afstand tussen beide rechten is ln K."""
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 4.0), sharey=True)
    x = np.linspace(1.6, 3.4, 100)  # 1000/T
    xs = 2.5  # hier is K = 1
    gevallen = [
        (axs[0], "exotherm: $E_{a,\\mathrm{heen}} < E_{a,\\mathrm{terug}}$", 80e3, 130e3),
        (axs[1], "endotherm: $E_{a,\\mathrm{heen}} > E_{a,\\mathrm{terug}}$", 130e3, 80e3),
    ]
    for ax, titel, Eh, Et in gevallen:
        lh = -Eh / _R * (x - xs) / 1e3
        lt = -Et / _R * (x - xs) / 1e3
        ax.plot(x, lh, color=K.blauw, lw=2.4)
        ax.plot(x, lt, color=K.rood, lw=2.4)
        ax.set_title(titel, fontsize=11)
        ax.set_xlabel("$1000/T$ (K$^{-1}$)  ← warmer")
        for xx in (1.95, 3.05):
            a, b = -Eh / _R * (xx - xs) / 1e3, -Et / _R * (xx - xs) / 1e3
            ax.annotate("", xy=(xx, a), xytext=(xx, b), arrowprops=dict(arrowstyle="<->", color=K.accent, lw=1.3))
            K_ = "K > 1" if a > b else "K < 1"
            label(ax, xx + 0.05, (a + b) / 2, f"$\\ln K$, {K_}", K.accent, fontsize=9.5, va="center")
        ax.set_xlim(1.6, 3.4)
        ax.set_ylim(-12, 12)
    label(axs[0], 2.25, 4.6, "terug (steiler)", K.rood, fontsize=10.5)
    label(axs[0], 2.1, -0.6, "heen", K.blauw, fontsize=10.5, va="top")
    label(axs[1], 2.25, 4.6, "heen (steiler)", K.blauw, fontsize=10.5)
    label(axs[1], 2.1, -0.6, "terug", K.rood, fontsize=10.5, va="top")
    axs[0].set_ylabel("$\\ln k$ (relatief)")
    return kader(fig)


def steady_state():
    """A -> I -> P met een reactief tussenproduct (k2 = 10 k1): [I] blijft klein en volgt
    na een korte aanloop de steady-state-waarde (k1/k2)[A]."""
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 4.0))
    k1, k2 = 1.0, 10.0
    t = np.linspace(0, 5, 600)
    A = np.exp(-k1 * t)
    I = k1 / (k2 - k1) * (np.exp(-k1 * t) - np.exp(-k2 * t))
    P = 1 - A - I
    ax = axs[0]
    ax.plot(t, A, color=K.blauw, lw=2.4)
    ax.plot(t, I, color=K.accent, lw=2.4)
    ax.plot(t, P, color=K.rood, lw=2.4)
    label(ax, 0.55, 0.30, "$A$", K.blauw, fontsize=12)
    label(ax, 1.9, 0.14, "tussenproduct $I$", K.accent, fontsize=11)
    label(ax, 2.6, 0.80, "$P$", K.rood, fontsize=12)
    ax.set_xlim(0, 5)
    ax.set_ylim(0, 1.05)
    ax.set_xlabel("$k_1t$")
    ax.set_ylabel("concentratie / $[A]_0$")
    ax.set_title("(a) alle concentraties", fontsize=11.5, color=K.tekst)
    ax = axs[1]
    ax.plot(t, I, color=K.accent, lw=2.4)
    ax.plot(t, k1 / k2 * A, color=K.oker, lw=1.6, ls="--")
    ax.axvspan(0, 0.3, color=K.vlak_grijs, lw=0)
    label(ax, 0.36, 0.093, "aanloop\n($\\approx 1/k_2$)", K.zacht, fontsize=10)
    label(ax, 1.6, 0.052, "exact", K.accent, fontsize=11)
    label(ax, 2.0, 0.030, "steady state: $[I] = (k_1/k_2)[A]$", K.oker, fontsize=10.5)
    ax.set_xlim(0, 5)
    ax.set_ylim(0, 0.105)
    ax.set_xlabel("$k_1t$")
    ax.set_ylabel("$[I]/[A]_0$ (vergroot)")
    ax.set_title("(b) het tussenproduct vergroot", fontsize=11.5, color=K.tekst)
    return kader(fig)


def michaelis_menten():
    """Michaelis-Menten: r/r_max tegen [S]/K_M, en de Lineweaver-Burk-rechte."""
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 4.0))
    ax = axs[0]
    s = np.linspace(0, 10, 400)
    r = s / (1 + s)
    ax.plot(s, r, color=K.accent, lw=2.4)
    ax.axhline(1, color=K.rood, ls="--", lw=1.3)
    ax.plot(s[s <= 0.75], s[s <= 0.75], color=K.blauw, ls="--", lw=1.3)
    ax.plot([1, 1, 0], [0, 0.5, 0.5], color=K.zacht, lw=1, ls=":")
    ax.plot(1, 0.5, "o", color=K.accent, ms=7)
    label(ax, 1.15, 0.40, "$[S] = K_M$: $r = r_{\\max}/2$", K.zacht, fontsize=10.5)
    label(ax, 1.6, 0.12, "eerste orde bij weinig substraat:\n$r \\approx (r_{\\max}/K_M)[S]$", K.blauw, fontsize=10)
    label(ax, 5.0, 1.04, "nulde orde: $r \\approx r_{\\max}$", K.rood, fontsize=10.5)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 1.15)
    ax.set_xlabel("$[S]/K_M$")
    ax.set_ylabel("$r/r_{\\max}$")
    ax.set_title("(a) snelheid en substraat", fontsize=11.5, color=K.tekst)
    ax = axs[1]
    x = np.linspace(-1.2, 4, 100)  # 1/[S] in eenheden 1/K_M
    ax.plot(x, 1 + x, color=K.accent, lw=2.4)
    xm = np.linspace(0.25, 4, 6)
    ax.plot(xm, 1 + xm, "o", color=K.accent, ms=6)
    ax.axhline(0, color=K.as_, lw=0.8)
    ax.axvline(0, color=K.as_, lw=0.8)
    ax.plot(0, 1, "o", color=K.rood, ms=7)
    ax.plot(-1, 0, "o", color=K.blauw, ms=7)
    label(ax, 0.15, 0.55, "snijpunt $1/r_{\\max}$", K.rood, fontsize=10.5)
    label(ax, -1.35, -0.48, "$-1/K_M$", K.blauw, fontsize=10.5)
    label(ax, 1.6, 4.2, "helling $K_M/r_{\\max}$", K.accent, fontsize=10.5)
    ax.set_xlim(-1.4, 4.2)
    ax.set_ylim(-0.6, 5.4)
    ax.set_xlabel("$1/[S]$ (eenheid $1/K_M$)")
    ax.set_ylabel("$1/r$ (eenheid $1/r_{\\max}$)")
    ax.set_title("(b) Lineweaver-Burk", fontsize=11.5, color=K.tekst)
    return kader(fig)
