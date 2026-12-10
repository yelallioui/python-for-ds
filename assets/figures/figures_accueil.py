"""Les quatre graphiques de l'en-tête de la vitrine : un par critère (Sexe, Classe, Port, Âge ; « Survie » garde la mosaïque de la page), produits avec Matplotlib et Seaborn
à partir du fichier du cours (s4_titanic_enrichi.csv, 891 passagers). Sortie : vitrine/figures/accueil-<critère>.svg (textes convertis en tracés,
fond transparent : ils se posent sur la carte sombre de la page) et, avec --apercu, des PNG pour relecture.

Usage : python figures_accueil.py [--donnees s4_titanic_enrichi.csv] [--sortie dossier] [--apercu dossier]
Le fichier de données est dans le dépôt de la séance 6 : python-for-ds-s06/mini-projet-06/data/s4_titanic_enrichi.csv
Les polices IBM Plex sont facultatives : à défaut, Matplotlib utilise DejaVu Sans.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib import font_manager as fm
from matplotlib.colors import LinearSegmentedColormap

ICI = Path(__file__).resolve().parent
DONNEES = ICI.parent / "tp" / "seance-06" / "mini-projet-06" / "data" / "s4_titanic_enrichi.csv"
POLICES = Path("/Users/yelallioui/claude-projects/yel-slides/system/fonts")
SORTIE = ICI / "figures"

BG, FG, MUTE, LIGNE = "#04141D", "#E6F3F8", "#8FB3C1", "#143848"
CYAN, CIEL, MENTHE, ARDOISE = "#46DCEE", "#A9BEFF", "#6FE6B8", "#5C7C92"
TAILLE = (6.0, 3.75)

for f in (sorted(POLICES.glob("IBMPlexSans-*.ttf")) + sorted(POLICES.glob("IBMPlexMono-*.ttf"))) if POLICES.is_dir() else []:
    fm.fontManager.addfont(str(f))
plt.rcParams.update({
    "font.family": ["IBM Plex Sans", "DejaVu Sans"], "svg.fonttype": "path", "figure.facecolor": "none", "axes.facecolor": "none", "savefig.transparent": True,
    "text.color": FG, "axes.labelcolor": MUTE, "xtick.color": MUTE, "ytick.color": MUTE, "axes.edgecolor": LIGNE, "font.size": 11,
})


def pourcent(x, n=0):
    return f"{x:.{n}f}".replace(".", ",") + " %"


def charger():
    d = pd.read_csv(DONNEES)
    d["age_reel"] = d["Age"].where(~d["Age_estime"])            # l'âge de S3/S4 a été rempli : on remet les 177 manquants
    return d


def habiller(ax, grille="y"):
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0, labelsize=10.5)
    if grille:
        ax.grid(axis=grille, color=LIGNE, linewidth=1, alpha=0.9)
    ax.set_axisbelow(True)


# ---------------------------------------------------------------------------------------------------------------- 2. Sexe : un diagramme en barres (Seaborn)
def sexe(d):
    d = d.assign(taux=100 * d["Survived"], groupe=d["Sex"].map({"female": "Femmes", "male": "Hommes"}))
    fig, ax = plt.subplots(figsize=TAILLE)
    sns.barplot(data=d, x="groupe", y="taux", hue="groupe", order=["Femmes", "Hommes"], hue_order=["Femmes", "Hommes"], palette={"Femmes": CYAN, "Hommes": CIEL},
                errorbar=("ci", 95), capsize=0.12, err_kws={"color": FG, "linewidth": 1.6}, width=0.55, saturation=1, ax=ax, legend=False)
    habiller(ax)
    ax.set_ylim(0, 100)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_yticklabels(["0", "25", "50", "75", "100\u202f%"])
    ax.set(xlabel="", ylabel="")
    moy = 100 * d["Survived"].mean()
    ax.axhline(moy, color=MUTE, linestyle=(0, (4, 4)), linewidth=1.2)
    ax.text(-0.46, moy + 2.5, f"tous les passagers : {pourcent(moy)}", color=MUTE, ha="left", fontsize=10)
    for x, nom in enumerate(["Femmes", "Hommes"]):
        taux = 100 * d[d["groupe"] == nom]["Survived"].mean()
        ax.text(x, taux / 2 if taux > 30 else taux + 12.5, pourcent(taux), ha="center", va="center", fontsize=26 if taux > 30 else 23, fontweight="semibold", color=BG if taux > 30 else FG)
    ax.set_xticks([0, 1])
    ax.set_xticklabels([f"Femmes\n{int((d['groupe'] == 'Femmes').sum())} passagères", f"Hommes\n{int((d['groupe'] == 'Hommes').sum())} passagers"], fontsize=11, color=FG, linespacing=1.5)
    fig.text(0.03, 0.965, "part de survivants, avec l'intervalle de confiance à 95 %", color=MUTE, fontsize=10, ha="left", va="center")
    fig.subplots_adjust(left=0.1, right=0.98, top=0.88, bottom=0.17)
    return fig


# ---------------------------------------------------------------------------------------------------------------- 3. Classe : barres horizontales empilées (Matplotlib)
def classe(d):
    fig, ax = plt.subplots(figsize=TAILLE)
    noms = ["1re classe", "2e classe", "3e classe"]
    parts = [d[d["Pclass"] == k]["Survived"].mean() * 100 for k in (1, 2, 3)]
    n = [int((d["Pclass"] == k).sum()) for k in (1, 2, 3)]
    y = np.arange(3)[::-1]
    h = 0.52
    ax.barh(y, parts, height=h, color=CYAN, label="ont survécu")
    ax.barh(y, [100 - p for p in parts], left=parts, height=h, color=ARDOISE, alpha=0.45, label="n'ont pas survécu")
    for yy, p in zip(y, parts):
        ax.text(p / 2, yy, pourcent(p), ha="center", va="center", fontsize=17, fontweight="semibold", color=BG)
        ax.text(p + (100 - p) / 2, yy, pourcent(100 - p), ha="center", va="center", fontsize=12.5, color=FG, alpha=0.85)
    habiller(ax, grille=None)
    ax.set_xlim(0, 100)
    ax.set_xticks([])
    ax.set_yticks(y)
    ax.set_yticklabels([f"{nom}\n{k} passagers" for nom, k in zip(noms, n)], fontsize=11, color=FG, linespacing=1.5)
    ax.axvline(100 * d["Survived"].mean(), ymin=0.04, ymax=0.9, color=FG, linewidth=1.1, linestyle=(0, (3, 4)), alpha=0.8)
    ax.text(100 * d["Survived"].mean(), 2.58, f"tous les passagers : {pourcent(100 * d['Survived'].mean())}", ha="center", va="bottom", fontsize=10, color=MUTE)
    ax.set_ylim(-0.5, 2.9)
    fig.subplots_adjust(left=0.2, right=0.98, top=0.97, bottom=0.04)
    return fig


# ---------------------------------------------------------------------------------------------------------------- 4. Port : une carte de chaleur port x classe (Seaborn)
def port(d):
    t = d.pivot_table(values="Survived", index="Ville", columns="Pclass", aggfunc=["mean", "size"])
    taux = (100 * t["mean"]).loc[["Cherbourg", "Queenstown", "Southampton"]]
    effectif = t["size"].loc[["Cherbourg", "Queenstown", "Southampton"]]
    fiable = effectif >= 10
    cmap = LinearSegmentedColormap.from_list("survie", ["#0E2A38", "#1D5B72", CYAN])
    fig, ax = plt.subplots(figsize=TAILLE)
    sns.heatmap(taux.where(fiable), ax=ax, cmap=cmap, vmin=0, vmax=80, annot=False, cbar=False, linewidths=4, linecolor="#04141D", square=False)
    for i, ville in enumerate(taux.index):
        for j, k in enumerate(taux.columns):
            if fiable.iloc[i, j]:
                clair = taux.iloc[i, j] > 40
                ax.text(j + 0.5, i + 0.43, pourcent(taux.iloc[i, j]), ha="center", va="center", fontsize=19, fontweight="semibold", color=BG if clair else FG)
                ax.text(j + 0.5, i + 0.74, f"{int(effectif.iloc[i, j])} passagers", ha="center", va="center", fontsize=9.5, color=BG if clair else MUTE)
            else:
                ax.add_patch(plt.Rectangle((j + 0.04, i + 0.04), 0.92, 0.92, fill=False, edgecolor=LIGNE, linewidth=1.2, linestyle=(0, (3, 3))))
                ax.text(j + 0.5, i + 0.5, f"{int(effectif.iloc[i, j])} passagers :\ntrop peu", ha="center", va="center", fontsize=9, color=MUTE, linespacing=1.3)
    ax.xaxis.tick_top()
    ax.set_xticklabels(["1re classe", "2e classe", "3e classe"], fontsize=11, color=FG)
    ax.set_yticklabels([f"{v}" for v in taux.index], fontsize=11.5, color=FG, rotation=0)
    ax.set(xlabel="", ylabel="")
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    fig.subplots_adjust(left=0.2, right=0.99, top=0.88, bottom=0.04)
    return fig


# ---------------------------------------------------------------------------------------------------------------- 5. Âge : un histogramme (Seaborn)
def age(d):
    a = d.assign(statut=d["Survived"].map({0: "ont disparu", 1: "ont survécu"}))
    a = a.dropna(subset=["age_reel"])
    fig, ax = plt.subplots(figsize=TAILLE)
    sns.histplot(data=a, x="age_reel", hue="statut", hue_order=["ont disparu", "ont survécu"], multiple="stack", bins=np.arange(0, 85, 5),
                 palette={"ont disparu": ARDOISE, "ont survécu": CYAN}, edgecolor="#04141D", linewidth=1.4, alpha=1, ax=ax, legend=False)
    for p in ax.patches:
        if p.get_facecolor()[:3] == matplotlib.colors.to_rgb(ARDOISE):
            p.set_alpha(0.5)
    habiller(ax)
    ax.set_xlim(0, 80)
    ax.set_xticks(range(0, 81, 10))
    ax.set_xlabel("âge, en années", color=MUTE, fontsize=10, loc="right")
    ax.set_ylabel("")
    ax.set_yticks([0, 50, 100])
    petits = a[a["age_reel"] <= 5]
    taux = 100 * petits["Survived"].mean()
    n_vivants = int(petits["Survived"].sum())
    ax.text(2.5, 40 + 5, pourcent(taux), color=CYAN, fontsize=12, fontweight="semibold", ha="center")
    fig.text(0.03, 0.965, f"enfants de 5 ans ou moins : {len(petits)} passagers, {n_vivants} survivants ({pourcent(taux)})", color=FG, fontsize=11.5, ha="left", va="center")
    ax.text(79, 118, f"{int(d['age_reel'].isna().sum())} âges inconnus, non tracés", color=MUTE, fontsize=10, ha="right", va="center")
    ax.text(0.99, 0.66, "ont survécu", transform=ax.transAxes, color=CYAN, fontsize=11, ha="right", fontweight="semibold")
    ax.text(0.99, 0.585, "ont disparu", transform=ax.transAxes, color=MUTE, fontsize=11, ha="right")
    ax.set_ylim(0, 128)
    fig.subplots_adjust(left=0.07, right=0.98, top=0.89, bottom=0.14)
    return fig


FIGURES = {"sexe": sexe, "classe": classe, "port": port, "age": age}      # « Survie » garde la mosaïque de la page (HTML)

if __name__ == "__main__":
    arg = lambda nom: Path(sys.argv[sys.argv.index(nom) + 1]) if nom in sys.argv else None
    if arg("--donnees"):
        DONNEES = arg("--donnees")
    if arg("--sortie"):
        SORTIE = arg("--sortie")
    SORTIE.mkdir(exist_ok=True, parents=True)
    apercu = arg("--apercu")
    d = charger()
    assert len(d) == 891 and int(d["Survived"].sum()) == 342
    for nom, f in FIGURES.items():
        fig = f(d)
        fig.savefig(SORTIE / f"accueil-{nom}.svg", format="svg")
        if apercu:
            apercu.mkdir(exist_ok=True, parents=True)
            fig.savefig(apercu / f"accueil-{nom}.png", dpi=170, transparent=False, facecolor=BG)
        plt.close(fig)
        print(nom, (SORTIE / f"accueil-{nom}.svg").stat().st_size // 1024, "Ko")
