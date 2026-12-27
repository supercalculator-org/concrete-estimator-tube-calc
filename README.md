**English** | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0 to 374.281 m³: One Concrete Tube, Four Seasonal Parameter Sets, a 374× Volume Gap

[![Domain](https://img.shields.io/badge/domain-Construction-%26-Civil-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CO-02-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite or download this repository using the three registered DOIs above.

**Winter and transition-season sets hit an invalid boundary (inner diameter > outer diameter) and return zero; only summer and extreme-temperature sets produce real volumes.**

| Field | Value |
| --- | --- |
| Content type | `data_trend_report` (trend) |
| Domain | Construction & Civil / 建筑与土木 (`CO`) |
| Sub-category | Concrete Structures / 混凝土结构 (`CO-02`) |
| Calculators | 2 |
| Article ID | `TRD-00801` |
| License | MIT © TRANSCEND DATA LLC |

## Key takeaways

> Of four seasonal/temperature parameter sets, two returned zero volume because inner diameter exceeded outer diameter, while the two valid sets ranged from 126.292 m³ to 374.281 m³ — the spread reflects parameter validity boundaries, not temperature alone.

### Questions answered in the full report

- **Why do the winter and transition-season sets return zero volume?**
- **Does the 0 to 374.281 m³ spread mean temperature dramatically affects volume?**
- **Can the 374.281 m³ from the extreme-temperature set be used directly for project pricing?**
- **How can I avoid zero volume?**

## Formula & parameter matrix

### Inputs

| Calculator | Input key | Type | Default | Unit | Allowed units |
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

### Outputs

| Calculator | Output key | Unit | Precision | Primary |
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

### Core formulas (extracted from src/ steps)

| Calculator | Formula |
| --- | --- |
| `concrete-tube--co-1055` | — |
| `co-02-007--co-1194` | — |

## Related calculators

Every calculator below is a real, dependency-free implementation in `src/`.

- **[Concrete Estimator - Tube](https://www.supercalculator.top/calc/concrete-tube--co-1055)** — `CO-1055` / `concrete-tube--co-1055`
  - Inputs: outer_diameter (m), inner_diameter (m), length (m), quantity (empty), wastage_factor (%)
  - Outputs: wall_thickness (m), single_volume (m³), total_volume (m³), total_volume_with_wastage (m³)
  - Standard ref: `REF-CO-02` · Source: `src/concrete-tube--co-1055.js`, `src/concrete-tube--co-1055.py`
- **[Cantilever Slab · Deflection Check](https://www.supercalculator.top/calc/co-02-007--co-1194)** — `CO-1194` / `co-02-007--co-1194`
  - Inputs: cantilever_length (mm), slab_thickness (mm), slab_width (mm), cover_thickness (mm), rebar_diameter (mm), rebar_area (mm²/m), dead_load (kN/m²), live_load (kN/m²), quasi_permanent_factor (-), long_term_coefficient (-), concrete_grade (-)
  - Outputs: deflection (mm), deflection_limit (mm), utilization_ratio (-), short_term_stiffness (N·mm²), long_term_stiffness (N·mm²), rebar_stress (N/mm²), psi_coefficient (-)
  - Standard ref: `REF-CO-02` · Source: `src/co-02-007--co-1194.js`, `src/co-02-007--co-1194.py`

## Repository layout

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

## Full report

- Full report (data comparison report): [https://www.supercalculator.top/insights/concrete-tube-seasonal-temperature-comparison](https://www.supercalculator.top/insights/concrete-tube-seasonal-temperature-comparison)

## Quick run

```bash
# Run all calculators against their sample_cases
node src/run_all.js

# Single calculator (Node, CommonJS)
node -e 'const {calculate}=require("./src/concrete-tube--co-1055.js"); console.log(calculate({"outer_diameter":1,"inner_diameter":0.8,"length":2,"quantity":10,"wastage_factor":5}, {"outer_diameter":"m","inner_diameter":"m","length":"m","quantity":"empty","wastage_factor":"%"}));'

# Single calculator (Python)
python -c "import runpy; m=runpy.run_path('src/concrete-tube--co-1055.py'); print(m['calculate']({'outer_diameter': 1, 'inner_diameter': 0.8, 'length': 2, 'quantity': 10, 'wastage_factor': 5}, {'outer_diameter': 'm', 'inner_diameter': 'm', 'length': 'm', 'quantity': 'empty', 'wastage_factor': '%'}))"
```

## Citation & DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## License

MIT © TRANSCEND DATA LLC. See LICENSE.
