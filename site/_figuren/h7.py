"""Figuren hoofdstuk 7 – Elektrochemie (cellen, elektrodekinetiek, corrosie, Pourbaix)."""
import numpy as np
from matplotlib.patches import FancyBboxPatch, Rectangle

from huisstijl import K, achter, figuur, kader, label, pijl, schema  # noqa: F401

_R, _T, _F = 8.314, 298.15, 96485.0
_LN10 = np.log(10)
_G_WATER = -237.13  # kJ/mol, NBS-tabellen

# Pourbaix-gegevens per metaalatoom: (naam, O-atomen, H-atomen, lading, dfG° kJ/mol, opgelost?)
# Bron: NBS Tables of Chemical Thermodynamic Properties (1982) en Pourbaix, Atlas (1974).
_SOORTEN = {
    "Zn": [("Zn", 0, 0, 0, 0.0, 0), ("Zn$^{2+}$", 0, 0, 2, -147.06, 1),
           ("Zn(OH)$_2$", 2, 2, 0, -553.5, 0), ("ZnO$_2^{2-}$", 2, 0, -2, -384.2, 1)],
    # Fe2+ en Fe3+: waarden van Pourbaix (-84.94 en -10.59 kJ/mol), zodat E°(Fe2+/Fe) = -0.44 V zoals in de tabel.
    "Fe": [("Fe", 0, 0, 0, 0.0, 0), ("Fe$^{2+}$", 0, 0, 2, -84.94, 1), ("Fe$^{3+}$", 0, 0, 3, -10.59, 1),
           ("Fe$_3$O$_4$", 4 / 3, 0, 0, -1015.4 / 3, 0), ("Fe$_2$O$_3$", 1.5, 0, 0, -742.2 / 2, 0),
           ("HFeO$_2^-$", 2, 1, -1, -379.2, 1)],
    "Cu": [("Cu", 0, 0, 0, 0.0, 0), ("Cu$^{2+}$", 0, 0, 2, 65.49, 1), ("Cu$_2$O", 0.5, 0, 0, -146.0 / 2, 0),
           ("CuO", 1, 0, 0, -129.7, 0), ("CuO$_2^{2-}$", 2, 0, -2, -183.6, 1)],
    "Al": [("Al", 0, 0, 0, 0.0, 0), ("Al$^{3+}$", 0, 0, 3, -485.0, 1),
           ("Al(OH)$_3$", 3, 3, 0, -1154.9, 0), ("Al(OH)$_4^-$", 4, 4, -1, -1305.3, 1)],
}


def _G(soort, E, pH, a=1e-6):
    """Gibbsenergie (J) van M + o H2O -> soort + m H+ + n e-, bij potentiaal E en pH."""
    _, o, h, z, g, opgelost = soort
    m = 2 * o - h
    n = m + z
    return (g * 1000 + (_R * _T * np.log(a) if opgelost else 0)
            - m * _R * _T * _LN10 * pH - o * _G_WATER * 1000 - n * _F * E)


def _pourbaix(ax, metaal, E_min, E_max, pH_min=-1, pH_max=15, plaats=None, titel=None, pijlen=None):
    pH = np.linspace(pH_min, pH_max, 640)
    E = np.linspace(E_min, E_max, 640)
    P, EE = np.meshgrid(pH, E)
    soorten = _SOORTEN[metaal]
    kaart = np.argmin([_G(s, EE, P) for s in soorten], axis=0)
    kleur = []
    for i, s in enumerate(soorten):
        if i == 0:
            kleur.append(K.vlak_groen)
        elif s[5]:
            kleur.append(K.vlak_rood)
        else:
            kleur.append(K.vlak_blauw)
    from matplotlib.colors import ListedColormap
    ax.imshow(kaart, origin="lower", extent=(pH_min, pH_max, E_min, E_max), aspect="auto",
              cmap=ListedColormap(kleur), vmin=-0.5, vmax=len(soorten) - 0.5, interpolation="nearest")
    ax.contour(P, EE, kaart, levels=np.arange(len(soorten)) + 0.5, colors=K.tekst, linewidths=1.3)
    # stabiliteitsgebied van water
    ax.plot(pH, 1.229 - 0.0592 * pH, color=K.accent, lw=1.6, ls=(0, (5, 3)))
    ax.plot(pH, -0.0592 * pH, color=K.accent, lw=1.6, ls=(0, (5, 3)))
    plaats = plaats or {}
    pijlen = pijlen or {}
    for i, s in enumerate(soorten):
        mask = kaart == i
        if not mask.any():
            continue
        if i in pijlen:
            (xt, yt), (xp, yp) = pijlen[i]
            ax.annotate(s[0], xy=(xp, yp), xytext=(xt, yt), color=K.tekst, fontsize=11, ha="center",
                        va="center", arrowprops=dict(arrowstyle="-", color=K.tekst, lw=1))
            continue
        x, y = plaats.get(i, (P[mask].mean(), EE[mask].mean()))
        ax.text(x, y, s[0], color=K.tekst, fontsize=11, ha="center", va="center")
    ax.set_xlim(pH_min, pH_max)
    ax.set_ylim(E_min, E_max)
    ax.set_xlabel("pH")
    ax.set_ylabel("potentiaal $E$ (V t.o.v. SHE)")
    if titel:
        ax.set_title(titel, color=K.tekst, fontsize=12)


# ------------------------------------------------------------- Daniell-cel
def daniell_cel():
    """Schema van de Daniell-cel."""
    fig, ax = figuur(6.8, 4.2)
    ax.set_xlim(0, 10)
    ax.set_ylim(-1.0, 6.4)
    ax.axis("off")
    for x0, kl, vlak, naam, opl in [(0.6, K.blauw, K.vlak_blauw, "Zn", "ZnSO$_4$(aq)"),
                                    (6.2, K.rood, K.vlak_rood, "Cu", "CuSO$_4$(aq)")]:
        ax.add_patch(Rectangle((x0, 0.4), 3.2, 2.6, facecolor=vlak, edgecolor=K.as_, lw=1.4))
        ax.add_patch(Rectangle((x0 + 1.35, 1.0), 0.5, 3.4, facecolor=kl, edgecolor=K.as_, lw=1))
        ax.text(x0 + 1.6, 4.65, naam, ha="center", color=K.tekst, fontsize=12, weight="bold")
        ax.text(x0 + 1.6, 0.65, opl, ha="center", color=K.tekst, fontsize=10.5)
    # zoutbrug
    ax.plot([3.3, 3.3, 6.7, 6.7], [2.0, 3.6, 3.6, 2.0], color=K.oker, lw=9, solid_capstyle="butt", alpha=0.85)
    ax.text(5.0, 3.85, "zoutbrug (ionen)", ha="center", color=K.oker, fontsize=10.5)
    # draad en voltmeter
    ax.plot([2.2, 2.2, 4.4], [4.4, 5.7, 5.7], color=K.as_, lw=1.6)
    ax.plot([5.6, 7.8, 7.8], [5.7, 5.7, 4.4], color=K.as_, lw=1.6)
    ax.add_patch(FancyBboxPatch((4.4, 5.3), 1.2, 0.8, boxstyle="round,pad=0.02,rounding_size=0.15",
                                facecolor=K.achtergrond, edgecolor=K.as_, lw=1.4))
    ax.text(5.0, 5.7, "1.10 V", ha="center", va="center", color=K.tekst, fontsize=11)
    pijl(ax, (2.8, 6.05), (4.1, 6.05), K.accent, 1.6)
    ax.text(3.45, 6.25, "e$^-$", ha="center", color=K.accent, fontsize=11)
    ax.text(2.2, -0.75, "anode (−): Zn → Zn$^{2+}$ + 2e$^-$", ha="center", color=K.blauw, fontsize=10.5)
    ax.text(7.8, -0.75, "kathode (+): Cu$^{2+}$ + 2e$^-$ → Cu", ha="center", color=K.rood, fontsize=10.5)
    return kader(fig)


# ------------------------------------------------------ elektrolyser
def elektrolyser_polarisatie():
    """Celspanning van een PEM-elektrolyser opgesplitst in verliezen."""
    fig, ax = figuur(6.6, 4.4)
    i = np.linspace(0.01, 2.5, 300)  # A/cm2
    E_rev = 1.229
    eta_a = 0.05 * np.log10(i / 1e-6)
    eta_k = 0.03 * np.log10(i / 1e-3)
    ohm = 0.15 * i
    lagen = [E_rev + 0 * i, E_rev + eta_k, E_rev + eta_k + eta_a, E_rev + eta_k + eta_a + ohm]
    vlak = [K.vlak_blauw, K.vlak_oker, K.vlak_rood]
    namen = ["kathode-overspanning", "anode-overspanning (O$_2$)", "ohmse verliezen $iR$"]
    for j in range(3):
        ax.fill_between(i, lagen[j], lagen[j + 1], color=vlak[j], lw=0)
    ax.plot(i, lagen[-1], color=K.tekst, lw=2.4)
    ax.axhline(E_rev, color=K.accent, lw=1.6)
    ax.axhline(1.481, color=K.paars, lw=1.4, ls=(0, (5, 3)))
    label(ax, 2.45, 1.20, "omkeerbaar: 1.23 V", K.accent, fontsize=10.5, ha="right", va="top")
    label(ax, 2.45, 1.47, "thermoneutraal: 1.48 V", K.paars, fontsize=10.5, ha="right", va="top")
    label(ax, 1.7, 1.30, namen[0], K.tekst, fontsize=10)
    label(ax, 1.0, 1.53, namen[1], K.tekst, fontsize=10)
    label(ax, 1.75, 1.83, namen[2], K.tekst, fontsize=10)
    label(ax, 0.55, 1.80, "celspanning", K.tekst, fontsize=11, ha="right")
    ax.set_xlim(0, 2.5)
    ax.set_ylim(1.1, 2.15)
    ax.set_xlabel("stroomdichtheid $i$ (A/cm$^2$)")
    ax.set_ylabel("celspanning (V)")
    return kader(fig)


# ------------------------------------------------------------- Evans
def evans_diagram():
    """Gemengde potentiaal: anodische Fe-oplossing en kathodische O2-reductie."""
    fig, ax = figuur(6.6, 4.4)
    logi = np.linspace(-9, -2, 400)  # log10 i (A/cm2)
    # anodisch: Fe -> Fe2+, E = Eeq + 0.06 log(i/i0)
    Ea = -0.59 + 0.06 * (logi - (-8))
    # kathodisch: O2-reductie, Tafel + diffusiegrens iL
    iL = 2e-5
    i = 10 ** logi
    Ek = np.where(i < iL * 0.999, 0.6 - 0.12 * (logi - (-10)) + 0.0296 * np.log10(np.clip(1 - i / iL, 1e-9, 1)), np.nan)
    ax.plot(logi, Ea, color=K.blauw, lw=2.4)
    ax.plot(logi, Ek, color=K.rood, lw=2.4)
    ax.plot([np.log10(iL)] * 2, [-0.8, np.nanmin(Ek)], color=K.rood, lw=2.4)
    # snijpunt
    from numpy import interp
    d = Ea - np.nan_to_num(Ek, nan=-9)
    j = np.argmin(np.abs(d[:np.searchsorted(logi, np.log10(iL))]))
    x0, y0 = logi[j], Ea[j]
    x0 = np.log10(iL)
    y0 = interp(x0, logi, Ea)
    ax.plot(x0, y0, "o", color=K.tekst, ms=7, zorder=5)
    ax.plot([x0, x0], [-0.8, y0], color=K.zacht, lw=1, ls=":")
    ax.plot([-9, x0], [y0, y0], color=K.zacht, lw=1, ls=":")
    label(ax, -8.9, y0 + 0.02, "$E_\\mathrm{corr}$", K.tekst, fontsize=11, va="bottom")
    label(ax, x0 + 0.1, -0.78, "$i_\\mathrm{corr}$", K.tekst, fontsize=11)
    label(ax, -8.8, -0.74, "Fe → Fe$^{2+}$ + 2e$^-$ (anodisch)", K.blauw, fontsize=10.5)
    label(ax, -7.2, 0.30, "O$_2$ + 2H$_2$O + 4e$^-$ → 4OH$^-$\n(kathodisch)", K.rood, fontsize=10.5)
    label(ax, -4.55, -0.05, "diffusiegrens:\nmeer O$_2$ of\nstroming → hoger $i_\\mathrm{corr}$", K.rood, fontsize=10, ha="left")
    ax.set_xlim(-9, -2)
    ax.set_ylim(-0.8, 0.8)
    ax.set_xlabel("log$_{10}$ stroomdichtheid (A/cm$^2$)")
    ax.set_ylabel("potentiaal $E$ (V t.o.v. SHE)")
    return kader(fig)


# --------------------------------------------------------- Pourbaix
def pourbaix_water():
    """Stabiliteitsgebied van water in het E-pH-vlak."""
    fig, ax = figuur(6.4, 4.4)
    pH = np.linspace(0, 14, 50)
    boven = 1.229 - 0.0592 * pH
    onder = -0.0592 * pH
    ax.fill_between(pH, onder, boven, color=K.vlak_accent, lw=0)
    ax.plot(pH, boven, color=K.accent, lw=2.2)
    ax.plot(pH, onder, color=K.accent, lw=2.2)
    label(ax, 7, 0.42, "water stabiel", K.accent, fontsize=12, ha="center")
    label(ax, 9.5, 1.15, "water wordt geoxideerd:\n2H$_2$O → O$_2$ + 4H$^+$ + 4e$^-$", K.rood, fontsize=10.5, ha="center")
    label(ax, 4.5, -0.85, "water wordt gereduceerd:\n2H$^+$ + 2e$^-$ → H$_2$", K.blauw, fontsize=10.5, ha="center")
    label(ax, 1.0, 1.25, "1.23 − 0.059 pH", K.accent, fontsize=10, rotation=-8)
    label(ax, 1.0, 0.03, "0 − 0.059 pH", K.accent, fontsize=10, rotation=-8)
    ax.annotate("", xy=(12, 1.229 - 0.0592 * 12), xytext=(12, -0.0592 * 12),
                arrowprops=dict(arrowstyle="<->", color=K.zacht, lw=1.2))
    label(ax, 12.2, 0.0, "1.23 V", K.zacht, fontsize=10)
    ax.set_xlim(0, 14)
    ax.set_ylim(-1.2, 1.6)
    ax.set_xlabel("pH")
    ax.set_ylabel("potentiaal $E$ (V t.o.v. SHE)")
    return kader(fig)


def pourbaix_zink():
    """Pourbaix-diagram van zink, 25 °C, ionactiviteit 10^-6."""
    fig, ax = figuur(6.4, 4.6)
    _pourbaix(ax, "Zn", -1.8, 1.4, -1, 15, plaats={0: (7, -1.5), 1: (3.5, 0.2), 2: (10.4, 0.2), 3: (13.5, 0.2)})
    label(ax, 3.5, -0.2, "corrosie", K.rood, fontsize=10, ha="center")
    label(ax, 10.4, -0.2, "passief", K.blauw, fontsize=10, ha="center")
    label(ax, 7, -1.68, "immuun", K.groen, fontsize=10, ha="center")
    return kader(fig)


def pourbaix_ijzer():
    """Pourbaix-diagram van ijzer, 25 °C, ionactiviteit 10^-6."""
    fig, ax = figuur(6.4, 4.8)
    _pourbaix(ax, "Fe", -1.4, 1.6, -1, 15,
              plaats={0: (6, -1.15), 1: (2.5, -0.1), 2: (0.3, 1.45), 3: (11, -0.53), 4: (9, 0.6)},
              pijlen={5: ((12.6, -1.25), (14.6, -0.93))})
    label(ax, 2.5, -0.3, "corrosie", K.rood, fontsize=10, ha="center")
    label(ax, 9, 0.4, "passief", K.blauw, fontsize=10, ha="center")
    label(ax, 6, -1.32, "immuun", K.groen, fontsize=10, ha="center")
    return kader(fig)


def pourbaix_al_cu():
    """Pourbaix-diagrammen van aluminium en koper naast elkaar."""
    fig, (a1, a2) = figuur(9.6, 4.4, ncols=2)
    _pourbaix(a1, "Al", -2.6, 1.4, -1, 15, titel="aluminium",
              plaats={0: (7, -2.4), 1: (1.5, -0.4), 2: (6.8, -1.25), 3: (12.5, -0.4)})
    _pourbaix(a2, "Cu", -1.0, 1.4, -1, 15, titel="koper",
              plaats={0: (7, -0.6), 1: (2.5, 0.9), 3: (9.5, 0.75), 4: (14.3, 0.75)},
              pijlen={2: ((11.2, -0.55), (9.5, 0.0))})
    a2.set_ylabel("")
    return kader(fig)


def waterstof_spanning():
    """Elektriciteitsverbruik per kg H2 in functie van de celspanning (Faraday), met kenmerkende spanningen."""
    fig, ax = figuur(6.6, 4.2)
    F, M = 96485.0, 2.016e-3
    U = np.linspace(1.0, 2.3, 100)
    kwh = 2 * F * U / M / 3.6e6
    ax.axvspan(1.0, 1.48, color=K.vlak_blauw, lw=0)
    ax.axvspan(1.48, 2.3, color=K.vlak_accent, lw=0)
    label(ax, 1.05, 58, "elektrolyser\nkoelt af", K.blauw, fontsize=10, va="top")
    label(ax, 2.25, 25, "elektrolyser warmt op:\nkoeling nodig", K.accent, fontsize=10, ha="right")
    ax.plot(U, kwh, color=K.tekst, lw=2.2)
    for u, nm, k in [(1.23, "omkeerbaar\n$\\Delta_rG^\\circ/nF$", K.groen), (1.48, "thermoneutraal\n$\\Delta_rH^\\circ/nF$", K.oker),
                     (1.9, "PEM bij\n2 A/cm²", K.rood)]:
        e = 2 * F * u / M / 3.6e6
        ax.plot(u, e, "o", color=k, ms=7, zorder=5)
        ax.plot([u, u], [20, e], color=k, lw=1, ls=":")
        if u < 1.3:
            label(ax, u + 0.03, e - 1.5, f"{nm}\n{u:.2f} V → {e:.1f} kWh/kg", k, fontsize=9.5, va="top")
        else:
            label(ax, u - 0.02, e + 1.2, f"{nm}\n{u:.2f} V → {e:.1f} kWh/kg", k, fontsize=9.5, ha="right", va="bottom")
    ax.set_xlim(1.0, 2.3)
    ax.set_ylim(20, 62)
    ax.set_xlabel("celspanning $U$ (V)")
    ax.set_ylabel("elektriciteit per kg H$_2$ (kWh/kg)")
    return kader(fig)


# ------------------------------------------------ casus: waterstof aan zee
def waterstof_zee():
    """Schema van de casus: windturbine op een stalen monopaal in zee, kabel naar een elektrolyser aan land."""
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon
    fig, ax = figuur(9.6, 5.0)
    schema(fig, ax)
    # lucht, zee, bodem
    ax.add_patch(Rectangle((0, 0.0), 6.2, 1.0, fc=K.vlak_oker, ec="none", zorder=0))
    ax.add_patch(Rectangle((0, 1.0), 6.2, 2.2, fc=K.vlak_blauw, ec="none", zorder=0))
    ax.plot([0, 6.2], [3.2, 3.2], color=K.blauw, lw=1.6)
    # kust en land
    ax.add_patch(Polygon([(6.2, 0.0), (6.2, 1.0), (6.9, 3.5), (10.0, 3.5), (10.0, 0.0)], closed=True,
                         fc=K.vlak_grijs, ec=K.zacht, lw=1.2, zorder=1))
    # monopaal + toren
    xp = 1.6
    ax.add_patch(Rectangle((xp - 0.18, 0.15), 0.36, 3.6, fc=K.zacht, ec=K.as_, lw=1.2, zorder=3))
    ax.add_patch(Rectangle((xp - 0.24, 3.75), 0.48, 0.25, fc=K.oker, ec=K.as_, lw=1.0, zorder=3))
    ax.plot([xp, xp], [4.0, 6.3], color=K.as_, lw=4, solid_capstyle="butt", zorder=3)
    ax.add_patch(Rectangle((xp - 0.1, 6.2), 0.55, 0.24, fc=K.achtergrond, ec=K.as_, lw=1.2, zorder=4))
    for hoek in (90, 210, 330):
        a = np.radians(hoek)
        ax.plot([xp - 0.12, xp - 0.12 + 1.3 * np.cos(a)], [6.32, 6.32 + 1.3 * np.sin(a)],
                color=K.as_, lw=2.2, solid_capstyle="round", zorder=4)
    # anodes op de paal
    for y in (1.35, 1.95, 2.55):
        for dx in (-0.30, 0.30):
            ax.add_patch(Rectangle((xp + dx - 0.07, y), 0.14, 0.32, fc=K.groen, ec=K.as_, lw=0.8, zorder=4))
    pijl(ax, (3.0, 1.5), (xp + 0.42, 1.5), K.groen, lw=1.4)
    label(ax, 3.05, 1.5, "opofferingsanodes\n(Al- of Zn-legering)", K.groen, va="center", fontsize=9.5)
    # zones
    for y0, y1, t in [(3.75, 4.3, "atmosfeer"), (2.95, 3.75, "spatzone"), (1.0, 2.95, "ondergedompeld"),
                      (0.15, 1.0, "in de bodem")]:
        ax.plot([0.55, 0.55], [y0 + 0.03, y1 - 0.03], color=K.tekst, lw=1.2)
        label(ax, 0.48, (y0 + y1) / 2, t, K.tekst, ha="right", va="center", fontsize=9.5)
    label(ax, 4.3, 3.0, "zeewater: pH 8.1,\n3.5 % zout, O$_2$ opgelost", K.blauw, ha="center", va="top", fontsize=9.5)
    # kabel
    ax.plot([xp, xp, 5.8, 6.6, 7.1], [0.6, 0.55, 0.55, 2.0, 3.5], color=K.oker, lw=2.2, zorder=2)
    label(ax, 4.0, 0.3, "stroomkabel", K.oker, ha="center", va="center", fontsize=9.5)
    # elektrolyser
    ax.add_patch(FancyBboxPatch((7.0, 3.55), 1.6, 1.2, boxstyle="round,pad=0.02,rounding_size=0.1",
                                fc=K.achtergrond, ec=K.accent, lw=1.8, zorder=3))
    label(ax, 7.8, 4.15, "elektrolyser\n2 H$_2$O → 2 H$_2$ + O$_2$", K.accent, ha="center", va="center", fontsize=9.5)
    ax.plot([7.1, 7.1], [3.5, 3.55], color=K.oker, lw=2.2)
    pijl(ax, (7.8, 5.6), (7.8, 4.8), K.blauw, lw=1.6)
    label(ax, 7.8, 5.65, "zuiver water", K.blauw, ha="center", va="bottom", fontsize=9.5)
    pijl(ax, (8.65, 4.45), (9.4, 4.45), K.groen, lw=2.2)
    label(ax, 9.45, 4.45, "H$_2$ → ammoniak,\n         methanol", K.groen, va="center", fontsize=9.5)
    pijl(ax, (8.65, 3.8), (9.4, 3.8), K.zacht, lw=1.4)
    label(ax, 9.45, 3.8, "O$_2$", K.zacht, va="center", fontsize=9.5)
    pijl(ax, (8.3, 4.8), (8.8, 5.4), K.rood, lw=1.4)
    label(ax, 8.85, 5.45, "warmte", K.rood, va="center", fontsize=9.5)
    ax.set_xlim(-1.3, 11.2)
    ax.set_ylim(0, 7.7)
    return kader(fig)


# ---------------------------------------------- elektrolyse en temperatuur
def _water_splitsen(T):
    """Δ_rH en Δ_rG (J per mol H2) van H2O -> H2 + 1/2 O2 met constante Δ_rC_p per fase (Kirchhoff).
    Vloeibaar water onder 100 °C, waterdamp erboven. Tabelwaarden bij 298 K (NIST)."""
    T = np.asarray(T, float)
    vl = dict(H=285830.0, S=163.3, Cp=28.84 + 0.5 * 29.38 - 75.29)
    gas = dict(H=241830.0, S=44.4, Cp=28.84 + 0.5 * 29.38 - 33.58)
    out_H, out_G = np.empty_like(T), np.empty_like(T)
    for d, m in ((vl, T < 373.15), (gas, T >= 373.15)):
        H = d["H"] + d["Cp"] * (T[m] - 298.15)
        S = d["S"] + d["Cp"] * np.log(T[m] / 298.15)
        out_H[m], out_G[m] = H, H - T[m] * S
    return out_H, out_G


def e_rev_temperatuur():
    """Omkeerbare en thermoneutrale spanning voor het splitsen van water, 0 tot 1000 °C, bij 1 bar."""
    fig, ax = figuur(6.6, 4.4)
    t = np.linspace(0, 1000, 1001)
    H, G = _water_splitsen(t + 273.15)
    Erev, Utn = G / (2 * _F), H / (2 * _F)
    vl, gas = t < 100, t >= 100
    for m in (vl, gas):
        ax.fill_between(t[m], Erev[m], Utn[m], color=K.vlak_oker, lw=0)
        ax.plot(t[m], Utn[m], color=K.oker, lw=2.4)
    ax.plot(t, Erev, color=K.groen, lw=2.4)
    ax.plot([100, 100], [Utn[gas][0], Utn[vl][-1]], color=K.oker, lw=1.2, ls=":")
    label(ax, 108, 1.37, "verdampings-\nwarmte", K.oker, fontsize=9.5, va="center")
    label(ax, 560, 1.285, "thermoneutraal $\\Delta_rH/2F$", K.oker, fontsize=10.5, ha="center", va="bottom")
    label(ax, 560, 1.12, "warmte $T\\Delta_rS$", K.oker, fontsize=10, ha="center", va="center")
    label(ax, 560, 1.005, "omkeerbaar $\\Delta_rG/2F$", K.groen, fontsize=10.5, ha="center", va="top")
    for t0, t1, naam in [(50, 90, "PEM en\nalkalisch"), (700, 850, "vaste-oxide-\nelektrolyse")]:
        ax.axvspan(t0, t1, color=K.vlak_accent, lw=0, zorder=0)
        label(ax, (t0 + t1) / 2, 0.86, naam, K.accent, fontsize=9.5, ha="center", va="bottom")
    for tt in (25, 80, 800):
        i = int(tt)
        ax.plot(tt, Erev[i], "o", color=K.groen, ms=5, zorder=5)
        ax.plot(tt, Utn[i], "o", color=K.oker, ms=5, zorder=5)
    ax.set_xlim(0, 1000)
    ax.set_ylim(0.85, 1.55)
    ax.set_xlabel("temperatuur (°C)")
    ax.set_ylabel("spanning (V)")
    return kader(fig)


# ----------------------------------------------------- corrosie: druppel
def corrosie_druppel():
    """Een druppel zout water op staal: anode in het midden, kathode aan de rand (beluchtingscel)."""
    from matplotlib.patches import Ellipse
    fig, ax = figuur(8.0, 3.9)
    schema(fig, ax)
    from matplotlib.patches import Polygon
    th = np.linspace(0, np.pi, 100)
    ax.add_patch(Polygon(np.c_[5 + 4.2 * np.cos(th), 2.2 * np.sin(th)], closed=True,
                         fc=K.vlak_blauw, ec=K.blauw, lw=1.6, zorder=1))
    ax.add_patch(Rectangle((-0.5, -1.2), 11.0, 1.2, fc=K.vlak_grijs, ec=K.as_, lw=1.4, zorder=2))
    label(ax, 10.3, -0.95, "staal", K.tekst, ha="right", fontsize=10.5)
    # put in het midden
    ax.add_patch(Polygon(np.c_[5 + 0.8 * np.cos(th), -0.3 * np.sin(th)], closed=False,
                         fc=K.vlak_blauw, ec="none", zorder=3))
    ax.plot(5 + 0.8 * np.cos(th), -0.3 * np.sin(th), color=K.rood, lw=1.6, zorder=4)
    label(ax, 5, -0.62, "anode: Fe → Fe$^{2+}$ + 2e$^-$", K.rood, ha="center", va="top", fontsize=10)
    # kathode aan de rand
    for x in (1.6, 8.4):
        ax.plot([x - 0.7, x + 0.7], [0.03, 0.03], color=K.groen, lw=4, zorder=4)
    label(ax, 1.6, -0.62, "kathode", K.groen, ha="center", va="top", fontsize=10)
    label(ax, 8.4, -0.62, "kathode", K.groen, ha="center", va="top", fontsize=10)
    label(ax, 8.6, 2.55, "O$_2$ + 2H$_2$O + 4e$^-$ → 4OH$^-$", K.groen, ha="center", fontsize=10)
    # zuurstof uit de lucht
    for x0, x1 in [(0.0, 1.3), (10.0, 8.7)]:
        pijl(ax, (x0, 1.9), (x1, 0.45), K.accent, lw=1.4)
    label(ax, 0.0, 2.0, "O$_2$ uit de lucht\n(korte weg)", K.accent, ha="center", va="bottom", fontsize=9.5)
    # elektronen door het metaal
    pijl(ax, (4.3, -0.25), (2.4, -0.25), K.tekst, lw=1.3)
    pijl(ax, (5.7, -0.25), (7.6, -0.25), K.tekst, lw=1.3)
    label(ax, 3.35, -0.33, "e$^-$", K.tekst, ha="center", va="top", fontsize=10, zorder=5)
    label(ax, 6.65, -0.33, "e$^-$", K.tekst, ha="center", va="top", fontsize=10, zorder=5)
    # ionen in de druppel en de roestring
    for sg in (1, -1):
        pijl(ax, (5 + sg * 0.6, 0.45), (5 + sg * 1.6, 0.9), K.rood, lw=1.2)
        pijl(ax, (5 + sg * 3.0, 0.5), (5 + sg * 2.45, 0.85), K.groen, lw=1.2)
    label(ax, 5.0, 0.55, "Fe$^{2+}$", K.rood, ha="center", va="bottom", fontsize=9.5)
    label(ax, 8.05, 0.55, "OH$^-$", K.groen, ha="left", va="bottom", fontsize=9.5)
    label(ax, 1.95, 0.55, "OH$^-$", K.groen, ha="right", va="bottom", fontsize=9.5)
    for x in (2.95, 7.05):
        ax.add_patch(Ellipse((x, 1.0), 0.6, 0.28, fc=K.oker, ec="none", alpha=0.85, zorder=4))
    label(ax, 5.0, 1.55, "roest: Fe(OH)$_2$ → FeOOH", K.oker, ha="center", fontsize=10)
    label(ax, 5.0, 2.45, "weinig O$_2$ in het midden", K.blauw, ha="center", fontsize=9.5)
    ax.set_xlim(-1.0, 10.8)
    ax.set_ylim(-1.3, 3.0)
    return kader(fig)


def pourbaix_ijzer_werkpunt():
    """Pourbaix-diagram van ijzer met werkpunten: staal in zeewater, kathodische bescherming, staal in beton."""
    fig, ax = figuur(6.4, 4.8)
    _pourbaix(ax, "Fe", -1.2, 1.0, 0, 14,
              plaats={0: (3, -1.0), 1: (3.0, 0.15), 3: (10.6, -0.5), 4: (10.0, 0.3)},
              pijlen={5: ((12.9, -1.08), (13.8, -0.88))})
    # staal in zeewater
    ax.plot(8.1, -0.45, "o", color=K.rood, ms=8, zorder=6)
    label(ax, 7.9, -0.40, "A: staal in zeewater", K.rood, ha="right", va="bottom", fontsize=10, bbox=achter())
    pijl(ax, (8.1, -0.50), (8.1, -0.82), K.groen, lw=2.2)
    ax.plot(8.1, -0.85, "o", color=K.groen, ms=8, zorder=6)
    label(ax, 7.9, -0.9, "B: kathodisch\nbeschermd", K.groen, ha="right", va="top", fontsize=10, bbox=achter())
    # staal in beton en carbonatatie
    ax.plot(12.8, 0.0, "o", color=K.blauw, ms=8, zorder=6)
    label(ax, 12.8, 0.08, "C: staal\nin beton", K.blauw, ha="center", va="bottom", fontsize=10, bbox=achter())
    pijl(ax, (12.6, -0.05), (9.3, -0.2), K.oker, lw=2.0)
    label(ax, 10.9, -0.30, "carbonatatie", K.oker, ha="center", va="top", fontsize=10, bbox=achter())
    return kader(fig)


# --------------------------------------------------- elektrolyser: schema en energie
def elektrolyser_schema():
    """Schema van een PEM-elektrolyser: twee elektroden, een membraan dat H+ geleidt, een uitwendige stroombron."""
    fig, ax = figuur(8.0, 4.8)
    schema(fig, ax)
    # compartimenten
    ax.add_patch(Rectangle((0.5, 0.5), 3.6, 3.4, fc=K.vlak_rood, ec=K.as_, lw=1.4))
    ax.add_patch(Rectangle((4.9, 0.5), 3.6, 3.4, fc=K.vlak_blauw, ec=K.as_, lw=1.4))
    # membraan en elektroden
    ax.add_patch(Rectangle((4.1, 0.5), 0.8, 3.4, fc=K.vlak_oker, ec=K.as_, lw=1.2))
    ax.add_patch(Rectangle((3.85, 0.5), 0.25, 3.4, fc=K.rood, ec=K.as_, lw=1.0))
    ax.add_patch(Rectangle((4.9, 0.5), 0.25, 3.4, fc=K.blauw, ec=K.as_, lw=1.0))
    label(ax, 4.5, 0.25, "membraan", K.oker, ha="center", va="top", fontsize=10)
    label(ax, 2.3, 3.6, "anode (+)", K.rood, ha="center", va="top", fontsize=11, weight="bold")
    label(ax, 6.7, 3.6, "kathode (−)", K.blauw, ha="center", va="top", fontsize=11, weight="bold")
    label(ax, 3.7, 2.2, "IrO$_2$", K.rood, ha="right", va="center", fontsize=9.5)
    label(ax, 5.3, 2.2, "Pt", K.blauw, ha="left", va="center", fontsize=9.5)
    # H+ door het membraan
    for y in (1.3, 2.0, 2.7):
        pijl(ax, (4.15, y), (4.85, y), K.oker, lw=1.6)
    label(ax, 4.5, 3.05, "H$^+$", K.oker, ha="center", va="bottom", fontsize=10.5)
    # halfreacties
    label(ax, 2.1, 1.4, "H$_2$O → ½ O$_2$\n+ 2 H$^+$ + 2 e$^-$", K.rood, ha="center", va="center", fontsize=10)
    label(ax, 6.9, 1.4, "2 H$^+$ + 2 e$^-$\n→ H$_2$", K.blauw, ha="center", va="center", fontsize=10)
    # in- en uitgangen
    pijl(ax, (-0.4, 0.9), (0.5, 0.9), K.blauw, lw=1.8)
    label(ax, -0.45, 0.9, "water", K.blauw, ha="right", va="center", fontsize=10)
    pijl(ax, (1.4, 3.9), (1.4, 4.6), K.zacht, lw=1.8)
    label(ax, 1.4, 4.65, "O$_2$ (+ water)", K.zacht, ha="center", va="bottom", fontsize=10)
    pijl(ax, (7.6, 3.9), (7.6, 4.6), K.groen, lw=1.8)
    label(ax, 7.6, 4.65, "H$_2$", K.groen, ha="center", va="bottom", fontsize=11)
    # stroombron en draden
    ax.plot([3.97, 3.97], [3.9, 4.95], color=K.as_, lw=1.6)
    ax.plot([5.03, 5.03], [3.9, 4.95], color=K.as_, lw=1.6)
    ax.add_patch(FancyBboxPatch((3.5, 4.95), 2.0, 0.75, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=K.achtergrond, ec=K.as_, lw=1.4))
    label(ax, 4.5, 5.47, "stroombron $U$", K.tekst, ha="center", va="center", fontsize=10.5)
    label(ax, 3.97, 5.13, "+", K.rood, ha="center", va="center", fontsize=13, weight="bold")
    label(ax, 5.03, 5.13, "−", K.blauw, ha="center", va="center", fontsize=13, weight="bold")
    pijl(ax, (3.75, 4.35), (3.75, 4.85), K.accent, lw=1.4)
    pijl(ax, (5.25, 4.85), (5.25, 4.35), K.accent, lw=1.4)
    label(ax, 3.65, 4.6, "e$^-$", K.accent, ha="right", va="center", fontsize=10.5)
    label(ax, 5.35, 4.6, "e$^-$", K.accent, ha="left", va="center", fontsize=10.5)
    ax.set_xlim(-1.6, 9.0)
    ax.set_ylim(0.0, 5.9)
    return kader(fig)


def elektrolyse_energie():
    """Energiebalans per mol H2 bij drie celspanningen: elektrische energie, warmte in of uit."""
    fig, ax = figuur(6.8, 4.4)
    F, dG, dH = 96485.0, 237.1, 285.8
    x = np.array([0, 1, 2])
    U = [1.23, 1.48, 1.90]
    w = 0.5
    for xi, u in zip(x, U):
        el = 2 * F * u / 1000
        ax.bar(xi, min(el, dH), w, color=K.vlak_accent, ec=K.accent, lw=1.6)
        if el < dH - 0.5:
            ax.bar(xi, dH - el, w, bottom=el, color=K.vlak_blauw, ec=K.blauw, lw=1.6, hatch="//")
            label(ax, xi, (el + dH) / 2, f"warmte in\n{dH - el:.0f} kJ", K.blauw, ha="center", va="center", fontsize=9.5, bbox=achter())
        elif el > dH + 0.5:
            ax.bar(xi, el - dH, w, bottom=dH, color=K.vlak_rood, ec=K.rood, lw=1.6, hatch="\\\\")
            label(ax, xi + 0.3, (el + dH) / 2, f"warmte uit\n{el - dH:.0f} kJ", K.rood, ha="left", va="center", fontsize=9.5)
        label(ax, xi, min(el, dH) / 2, f"stroom\n$2FU$ =\n{el:.0f} kJ", K.accent, ha="center", va="center", fontsize=9.5)
    ax.axhline(dH, color=K.oker, lw=1.6, ls=(0, (5, 3)))
    ax.axhline(dG, color=K.groen, lw=1.6, ls=(0, (5, 3)))
    label(ax, 2.32, dH - 5, "$\\Delta_rH^\\circ$ = 286 kJ", K.oker, ha="left", va="top", fontsize=10)
    label(ax, 2.32, dG - 5, "$\\Delta_rG^\\circ$ = 237 kJ", K.groen, ha="left", va="top", fontsize=10)
    ax.set_xticks(x, ["1.23 V\nomkeerbaar", "1.48 V\nthermoneutraal", "1.90 V\nPEM bij 2 A/cm²"])
    ax.set_xlim(-0.5, 3.25)
    ax.set_ylim(0, 400)
    ax.set_ylabel("energie per mol H$_2$ (kJ)")
    return kader(fig)
