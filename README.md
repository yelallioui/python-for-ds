# Python pour les sciences de données

Page d'accueil du module (Master IA‑GI · FPK / USMS) : la chaîne de la donnée en six séances, un accès à chaque dépôt de séance, les présentations (diapos en PDF) et les aide‑mémoire à télécharger, et le contact de l'auteur, **Pr. Youssouf EL ALLIOUI**.

**Adresse : https://yelallioui.github.io/python-for-ds/**

## Contenu

| Chemin | Rôle |
|---|---|
| `index.html` | la page (HTML, CSS et JavaScript, sans outil de construction) |
| `presentations/Diapos-S1…S6.pdf` | les six présentations du cours en PDF (une quarantaine de diapos chacune) |
| `presentations/diapos/` | chaque diapo des six PDF en image WebP (1600 px), pour la visionneuse de la page, et `textes.json` (le début du texte de chaque diapo, pour les lecteurs d'écran) |
| `seance-1-rappels-python/` … `seance-6-analyser-conclure/` | une page HTML statique par séance (programme, notions, plan des diapos avec un lien vers chacune, démarrage) |
| `sitemap.xml`, `404.html`, `favicon.ico` | plan du site pour les moteurs de recherche, page d'erreur, icône |
| `google….html` | fichier de vérification de propriété du site pour Google Search Console (à laisser en ligne) |
| `assets/site.css`, `assets/fonts/` | la feuille de styles partagée par les pages de séance ; les polices du site (SIL Open Font License 1.1, voir `assets/fonts/LICENSES.txt`) |
| `assets/partage/` | les sept cartes de partage (2400 × 1254, soit 1200 × 627 à double résolution, pour LinkedIn, Facebook, WhatsApp…) : l'accueil et les six séances, dessinées par `cartes_partage.py` |
| `aide-memoire/Guide-S1…S6.pdf` | les six aide‑mémoire, deux pages A4 paysage chacun |
| `aide-memoire/img/` | leurs pages en images, pour la visionneuse de la page |
| `assets/` | portrait, image de partage |
| `assets/figures/` | les graphiques de l'en-tête (SVG) et le script `figures_accueil.py` qui les dessine avec Matplotlib et Seaborn |
| `LICENSE` | la licence CC BY-NC-SA 4.0 (texte officiel) |

## Les dépôts de séance

[S1](https://github.com/yelallioui/python-for-ds-s01) · [S2](https://github.com/yelallioui/python-for-ds-s02) · [S3](https://github.com/yelallioui/python-for-ds-s03) · [S4](https://github.com/yelallioui/python-for-ds-s04) · [S5](https://github.com/yelallioui/python-for-ds-s05) · [S6](https://github.com/yelallioui/python-for-ds-s06)

## Les graphiques de l'en-tête

Les quatre graphiques qui s'affichent quand on touche « Sexe », « Classe », « Port » ou « Âge » sont de vraies figures **Matplotlib** et **Seaborn**, dessinées d'après le fichier du cours (`s4_titanic_enrichi.csv`, 891 passagers). Pour les refaire : `python assets/figures/figures_accueil.py --donnees s4_titanic_enrichi.csv --sortie figures` (le fichier est dans le dépôt [python-for-ds-s06](https://github.com/yelallioui/python-for-ds-s06), dossier `mini-projet-06/data/`).

## 📄 Licence

© 2026 **Pr. Youssouf EL ALLIOUI**, USMS Khouribga. Ce cours (textes, notebooks, diapos, aide‑mémoire) est publié sous licence **[Creative Commons Attribution - Pas d'Utilisation Commerciale - Partage dans les Mêmes Conditions 4.0 International (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.fr)**. Le texte complet est dans le fichier [`LICENSE`](LICENSE).

- Vous pouvez **copier, partager et adapter** ce cours pour un usage non commercial, **à condition de me citer** et de publier vos versions modifiées **sous la même licence**.
- Pour tout **usage commercial** (une formation payante, par exemple), écrivez‑moi : [y.elallioui@usms.ma](mailto:y.elallioui@usms.ma).
- **Exception : le portrait de l'auteur** (`assets/youssouf-el-allioui.jpg`) n'est pas couvert par cette licence : tous droits réservés.
- **Exception : les polices** (`assets/fonts/`) sont Bricolage Grotesque et IBM Plex, sous leur propre licence, la SIL Open Font License 1.1 (voir `assets/fonts/LICENSES.txt`).

Pour me citer : « Python pour les sciences de données », Pr. Youssouf EL ALLIOUI, USMS Khouribga, https://yelallioui.github.io/python-for-ds/, CC BY-NC-SA 4.0.

_Version 1.0 · mise à jour le 9 décembre 2026._

## Tester en local

```bash
python3 -m http.server 8000
# puis ouvrir http://localhost:8000
```
