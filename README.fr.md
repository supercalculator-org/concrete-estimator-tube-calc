[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | **Français** | [Español](README.es.md)

# De 0 à 374,281 m³ : un même tube en béton, quatre jeux de paramètres saisonniers, un écart de volume de 374×

[![Domain](https://img.shields.io/badge/domain-Construction-%26-Civil-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CO-02-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Citez ou téléchargez ce dépôt via les trois DOI enregistrés ci-dessus.

**Les jeux hiver et intersaison déclenchent une limite invalide (diamètre intérieur > diamètre extérieur) et renvoient zéro ; seuls les jeux été et température extrême produisent des volumes réels.**

| Champ | Valeur |
| --- | --- |
| Type de contenu | `data_trend_report` (trend) |
| Domaine | Construction & Civil / 建筑与土木 (`CO`) |
| Sous-catégorie | Concrete Structures / 混凝土结构 (`CO-02`) |
| Calculateurs associés | 2 |
| ID de l’article | `TRD-00801` |
| Licence | MIT © TRANSCEND DATA LLC |

## Points clés

> Sur quatre jeux de paramètres saisonniers/température, deux renvoient un volume nul car le diamètre intérieur dépasse le diamètre extérieur, tandis que les deux jeux valides vont de 126,292 m³ à 374,281 m³ — l'écart reflète des limites de validité des paramètres, non la seule température.

### Questions traitées dans le rapport complet

- **Pourquoi les jeux hiver et intersaison renvoient-ils un volume nul ?**
- **L'écart de 0 à 374,281 m³ signifie-t-il que la température influence fortement le volume ?**
- **Le volume de 374,281 m³ du jeu température extrême peut-il servir directement au chiffrage ?**
- **Comment éviter un volume nul ?**

## Matrice des formules et paramètres

### Entrées

| Calculateur | Clé d’entrée | Type | Valeur par défaut | Unité | Unités autorisées |
| --- | --- | --- | ---: | --- | --- |
| `concrete-tube--co-1055` | `outer_diameter` | number | 1 | m | m, cm, mm, in, ft |
| `concrete-tube--co-1055` | `inner_diameter` | number | 0.8 | m | m, cm, mm, in, ft |
| `concrete-tube--co-1055` | `length` | number | 2 | m | m, cm, mm, in, ft, yd |
| `concrete-tube--co-1055` | `quantity` | number | 10 | empty | empty |
| `concrete-tube--co-1055` | `wastage_factor` | number | 5 | % | % |
| `co-02-007--co-1194` | `cantilever_length` | number | 1500 | mm | mm, m, in, ft |
| `co-02-007--co-1194` | `slab_thickness` | number | 110 | mm | mm, m, in |
| `co-02-007--co-1194` | `slab_width` | number | 1000 | mm | mm, m |
| `co-02-007--co-1194` | `cover_thickness` | number | 20 | mm | mm |
| `co-02-007--co-1194` | `rebar_diameter` | number | 10 | mm | mm |
| `co-02-007--co-1194` | `rebar_area` | number | 393 | mm²/m | mm²/m, cm²/m |
| `co-02-007--co-1194` | `dead_load` | number | 3.5 | kN/m² | kN/m², N/mm² |
| `co-02-007--co-1194` | `live_load` | number | 2.5 | kN/m² | kN/m², N/mm² |
| `co-02-007--co-1194` | `quasi_permanent_factor` | number | 0.5 | - | - |
| `co-02-007--co-1194` | `long_term_coefficient` | number | 2 | - | - |
| `co-02-007--co-1194` | `concrete_grade` | select | C30 | - | - |

### Sorties

| Calculateur | Clé de sortie | Unité | Précision | Sortie principale |
| --- | --- | --- | ---: | :---: |
| `concrete-tube--co-1055` | `wall_thickness` | m | 4 |  |
| `concrete-tube--co-1055` | `single_volume` | m³ | 4 |  |
| `concrete-tube--co-1055` | `total_volume` | m³ | 3 | ✓ |
| `concrete-tube--co-1055` | `total_volume_with_wastage` | m³ | 3 |  |
| `co-02-007--co-1194` | `deflection` | mm | 3 | ✓ |
| `co-02-007--co-1194` | `deflection_limit` | mm | 3 |  |
| `co-02-007--co-1194` | `utilization_ratio` | - | 4 |  |
| `co-02-007--co-1194` | `short_term_stiffness` | N·mm² | 3 |  |
| `co-02-007--co-1194` | `long_term_stiffness` | N·mm² | 3 |  |
| `co-02-007--co-1194` | `rebar_stress` | N/mm² | 2 |  |
| `co-02-007--co-1194` | `psi_coefficient` | - | 3 |  |

### Formules principales (extraites des étapes src/)

| Calculateur | Formule |
| --- | --- |
| `concrete-tube--co-1055` | — |
| `co-02-007--co-1194` | — |

## Calculateurs associés

Chaque calculateur ci-dessous est une implémentation réelle sans dépendance externe dans `src/`.

- **[Estimateur de béton - Tube](https://www.supercalculator.top/fr/calc/concrete-tube--co-1055)** — `CO-1055` / `concrete-tube--co-1055`
  - Entrées: outer_diameter (m), inner_diameter (m), length (m), quantity (empty), wastage_factor (%)
  - Sorties: wall_thickness (m), single_volume (m³), total_volume (m³), total_volume_with_wastage (m³)
  - Référence normative: `REF-CO-02` · Source: `src/concrete-tube--co-1055.js`, `src/concrete-tube--co-1055.py`
- **[Dalle en porte-à-faux · Vérification de flèche](https://www.supercalculator.top/fr/calc/co-02-007--co-1194)** — `CO-1194` / `co-02-007--co-1194`
  - Entrées: cantilever_length (mm), slab_thickness (mm), slab_width (mm), cover_thickness (mm), rebar_diameter (mm), rebar_area (mm²/m), dead_load (kN/m²), live_load (kN/m²), quasi_permanent_factor (-), long_term_coefficient (-), concrete_grade (-)
  - Sorties: deflection (mm), deflection_limit (mm), utilization_ratio (-), short_term_stiffness (N·mm²), long_term_stiffness (N·mm²), rebar_stress (N/mm²), psi_coefficient (-)
  - Référence normative: `REF-CO-02` · Source: `src/co-02-007--co-1194.js`, `src/co-02-007--co-1194.py`

## Structure du dépôt

```text
0-to-374-281-m3-one-concrete-tube-four-seasonal-parameter-sets-a-volume-gap/
├── README.md · README.zh-CN.md · README.zh-TW.md
├── README.ja.md · README.fr.md · README.es.md
├── insights.md
├── SKILL.md
├── mcp-config.json
├── preview.html
├── package.json
├── LICENSE
├── src/   (one .js + .py per calculator, plus run_all.js)
├── data/  (sample_cases.json, chart_data.json)
└── assets/ (optional cover.webp)
```

## Rapport complet

- Rapport complet (rapport de comparaison de données): [https://www.supercalculator.top/fr/insights/concrete-tube-seasonal-temperature-comparison](https://www.supercalculator.top/fr/insights/concrete-tube-seasonal-temperature-comparison)

## Démarrage rapide

```bash
# Exécuter tous les calculateurs avec leurs sample_cases
node src/run_all.js

# Un calculateur (Node, CommonJS)
node -e 'const {calculate}=require("./src/concrete-tube--co-1055.js"); console.log(calculate({"outer_diameter":1,"inner_diameter":0.8,"length":2,"quantity":10,"wastage_factor":5}, {"outer_diameter":"m","inner_diameter":"m","length":"m","quantity":"empty","wastage_factor":"%"}));'

# Un calculateur (Python)
python -c "import runpy; m=runpy.run_path('src/concrete-tube--co-1055.py'); print(m['calculate']({'outer_diameter': 1, 'inner_diameter': 0.8, 'length': 2, 'quantity': 10, 'wastage_factor': 5}, {'outer_diameter': 'm', 'inner_diameter': 'm', 'length': 'm', 'quantity': 'empty', 'wastage_factor': '%'}))"
```

## Citation et DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licence

MIT © TRANSCEND DATA LLC. Voir LICENSE.
