# energie-france-ouvert

Nucléaire, data centers propres et tableau de bord open data de l'électricité en France.

Ce dépôt réunit quatre documents de fond et un tableau de bord public, factuel et neutre, qui présente des données vérifiables du système électrique français à partir de sources publiques primaires.

**Tableau de bord en ligne :** https://sylvainclx.github.io/energie-france-ouvert/

## Contenu

| Élément | Fichier |
|---|---|
| Manifeste « Sortir de la pénurie énergétique pour protéger le vivant » — note d'orientation personnelle de l'auteur, distincte des données et de la méthode, qui sont factuelles | [docs/manifeste_abondance_vivant.md](docs/manifeste_abondance_vivant.md) |
| Corrections apportées | [CORRECTIONS.md](CORRECTIONS.md) |
| Dossier consolidé v2.2 — Nucléaire français, data centers propres et tableau de bord public | [docs/dossier_nucleaire_datacenters_v2_2.md](docs/dossier_nucleaire_datacenters_v2_2.md) |
| Contexte européen et mondial 2026 : prix industriels Eurostat, contraintes de raccordement en Europe, 4 contraintes possibles en France, financement EPR2 et protocole de contre-vérification | [docs/contexte_europeen_mondial_2026.md](docs/contexte_europeen_mondial_2026.md) |
| Executive Summary in English for international readers | [docs/executive_summary_en.md](docs/executive_summary_en.md) |
| Tableau de bord (site statique) | [site/index.html](site/index.html) |
| Script de collecte ODRE (Python 3, bibliothèque standard uniquement) | [scripts/fetch_odre.py](scripts/fetch_odre.py) |
| Instantané des données | [site/data/snapshot.json](site/data/snapshot.json) |
| Mise à jour et publication automatiques | [.github/workflows/pages.yml](.github/workflows/pages.yml) |

## Tableau de bord

Le tableau de bord affiche :

- les derniers indicateurs temps réel d'éCO2mix : consommation nationale, production nucléaire et sa part dans la production, intensité carbone, soldes des échanges physiques et commerciaux, ainsi que la puissance nucléaire installée ;
- la courbe des dernières 48 heures du mix électrique (consommation, nucléaire, hydraulique, éolien, solaire, gaz) ;
- le contexte consolidé et définitif par année, avec les soldes physique et commercial et leurs contre-indicateurs (pas de temps importateurs, pointe d'importation) ;
- la production nucléaire nette mensuelle et le parc installé par filière ;
- les échanges commerciaux aux frontières : extrêmes quotidiens et solde net journalier et annuel.

Les graphiques sont dessinés en SVG par le navigateur, sans bibliothèque externe.

### Sources

Six jeux publiés par RTE sur ODRE, sous Licence Ouverte v2.0 (Etalab), sans clé d'API :

1. [`eco2mix-national-tr`](https://odre.opendatasoft.com/explore/dataset/eco2mix-national-tr/)
2. [`eco2mix-national-cons-def`](https://odre.opendatasoft.com/explore/dataset/eco2mix-national-cons-def/)
3. [`production-nette-nucleaire`](https://odre.opendatasoft.com/explore/dataset/production-nette-nucleaire/)
4. [`parc-prod-par-filiere`](https://odre.opendatasoft.com/explore/dataset/parc-prod-par-filiere/)
5. [`imports-exports-commerciaux`](https://odre.opendatasoft.com/explore/dataset/imports-exports-commerciaux/)
6. [`extremas-quotidiens-flux-commerciaux`](https://odre.opendatasoft.com/explore/dataset/extremas-quotidiens-flux-commerciaux/)

Les prix spot français sont exclus du tableau de bord : ces données de marché sont la propriété d'EPEX SPOT SE et de Nord Pool AS, et leur réutilisation publique est soumise à leurs conditions de licence. La section « Méthode, sources et licences » du tableau de bord le précise.

### Mise à jour

```bash
python3 scripts/fetch_odre.py
python3 -m http.server 8000 --directory site
```

Le workflow GitHub Actions exécute la collecte toutes les six heures, à chaque envoi sur `main` et à la demande, puis publie le dossier `site/` sur GitHub Pages. La licence déclarée et les colonnes attendues de chaque jeu sont contrôlées à chaque collecte ; en cas d'échec, la dernière version valide du jeu est conservée avec un avertissement daté.

## Transparence

Projet initié et tenu à jour à titre personnel par Sylvain Clavelloux, rédigé et vérifié avec l'appui de plusieurs SI (systèmes intelligents) différentes à partir de sources publiques primaires ; toute erreur signalée avec source sera corrigée. Les corrections sont consignées dans [CORRECTIONS.md](CORRECTIONS.md).

## Licences

- Code (script, page, styles, workflow) : [EUPL-1.2](https://eupl.eu/1.2/fr/) — voir [LICENSE-CODE](LICENSE-CODE).
- Textes et documents : [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr) — voir [LICENSE-DOCS](LICENSE-DOCS).
- Données publiques ODRE / RTE : [Licence Ouverte Etalab 2.0](https://www.etalab.gouv.fr/wp-content/uploads/2017/04/ETALAB-Licence-Ouverte-v2.0.pdf). Source : RTE, via ODRE (odre.opendatasoft.com).
