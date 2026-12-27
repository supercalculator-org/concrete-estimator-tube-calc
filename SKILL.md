---
name: 0-to-374-281-m3-one-concrete-tube-four-seasonal-parameter-sets-a-volume-gap
description: 'Data comparison report: 0 to 374.281 m³: One Concrete Tube, Four Seasonal Parameter Sets, a 374× Volume Gap. 2 dependency-free calculators with step-by-step formulas, units, thresholds and sample cases. Run python/node scripts under src/ locally; no network access required.'
triggers:
  - '0 to 374.281 m³: One Concrete Tube, Four Seasonal Parameter Sets, a 374× Volume Gap'
  - 'concrete tube volume'
  - 'seasonal temperature'
  - 'concrete estimator'
  - 'wall thickness'
  - 'volume comparison'
  - 'concrete-tube--co-1055'
  - 'co-02-007--co-1194'
---

# 0 to 374.281 m³: One Concrete Tube, Four Seasonal Parameter Sets, a 374× Volume Gap

[![Domain](https://img.shields.io/badge/domain-Construction-%26-Civil-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CO-02-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

Winter and transition-season sets hit an invalid boundary (inner diameter > outer diameter) and return zero; only summer and extreme-temperature sets produce real volumes.

Domain: **Construction & Civil / 建筑与土木** (`CO`), sub-category `CO-02` (Concrete Structures). Article `TRD-00801`, key `concrete-tube-seasonal-temperature-comparison`.

## What this skill provides

- 2 real calculators, each implemented as a pure function in `src/<slug>.js` (CommonJS `calculate(inputs, units)`) and `src/<slug>.py` (Python `calculate(inputs, units)`).
- Every call returns `{ outputs, steps, status, triggered_threshold_index }`; `steps` is a numbered, fully substituted formula chain suitable for audit trails.
- `data/sample_cases.json` holds 5 typical operating cases per calculator; `data/chart_data.json` (trend reports) holds the raw comparison series.
- Zero network calls, zero external dependencies, zero data retention.

## Tools, inputs and outputs

### `CO-1055` — Concrete Estimator - Tube

- Slug: `concrete-tube--co-1055` · Site: https://www.supercalculator.top/calc/concrete-tube--co-1055 · Standard: `REF-CO-02`
- Source: `src/concrete-tube--co-1055.js` / `src/concrete-tube--co-1055.py`
- Inputs:
  - `outer_diameter` (number, default `1`, unit `m`, allowed: m / cm / mm / in / ft)
  - `inner_diameter` (number, default `0.8`, unit `m`, allowed: m / cm / mm / in / ft)
  - `length` (number, default `2`, unit `m`, allowed: m / cm / mm / in / ft / yd)
  - `quantity` (number, default `10`, unit `empty`, allowed: empty)
  - `wastage_factor` (number, default `5`, unit `%`, allowed: %)
- Outputs:
  - `wall_thickness` (unit `m`, precision 4)
  - `single_volume` (unit `m³`, precision 4)
  - `total_volume` (unit `m³`, precision 3, PRIMARY)
  - `total_volume_with_wastage` (unit `m³`, precision 3)

### `CO-1194` — Cantilever Slab · Deflection Check

- Slug: `co-02-007--co-1194` · Site: https://www.supercalculator.top/calc/co-02-007--co-1194 · Standard: `REF-CO-02`
- Source: `src/co-02-007--co-1194.js` / `src/co-02-007--co-1194.py`
- Inputs:
  - `cantilever_length` (number, default `1500`, unit `mm`, allowed: mm / m / in / ft)
  - `slab_thickness` (number, default `110`, unit `mm`, allowed: mm / m / in)
  - `slab_width` (number, default `1000`, unit `mm`, allowed: mm / m)
  - `cover_thickness` (number, default `20`, unit `mm`, allowed: mm)
  - `rebar_diameter` (number, default `10`, unit `mm`, allowed: mm)
  - `rebar_area` (number, default `393`, unit `mm²/m`, allowed: mm²/m / cm²/m)
  - `dead_load` (number, default `3.5`, unit `kN/m²`, allowed: kN/m² / N/mm²)
  - `live_load` (number, default `2.5`, unit `kN/m²`, allowed: kN/m² / N/mm²)
  - `quasi_permanent_factor` (number, default `0.5`, unit `-`, allowed: -)
  - `long_term_coefficient` (number, default `2`, unit `-`, allowed: -)
  - `concrete_grade` (select, default `C30`, unit `-`, allowed: -)
- Outputs:
  - `deflection` (unit `mm`, precision 3, PRIMARY)
  - `deflection_limit` (unit `mm`, precision 3)
  - `utilization_ratio` (unit `-`, precision 4)
  - `short_term_stiffness` (unit `N·mm²`, precision 3)
  - `long_term_stiffness` (unit `N·mm²`, precision 3)
  - `rebar_stress` (unit `N/mm²`, precision 2)
  - `psi_coefficient` (unit `-`, precision 3)

## When to use

- Answering quantitative questions in Construction & Civil / Concrete Structures, especially unit conversions and threshold interpretation.
- Reproducing any number in the linked Insights article from first principles.
- Building an auditable calculation chain; each `steps` entry carries `formula`, `substituted`, `value` and `unit`.
- Cross-checking against the hosted calculators at https://www.supercalculator.top/calc/<slug> or exporting a PDF report with an audit chain.

## Commands (local scripts)

```bash
# Run every calculator against its sample_cases (no install needed)
node src/run_all.js

# One calculator, Node
node -e 'const {calculate}=require("./src/concrete-tube--co-1055.js"); console.log(calculate({"outer_diameter":1,"inner_diameter":0.8,"length":2,"quantity":10,"wastage_factor":5}, {"outer_diameter":"m","inner_diameter":"m","length":"m","quantity":"empty","wastage_factor":"%"}));'

# One calculator, Python
python -c "import runpy; m=runpy.run_path('src/concrete-tube--co-1055.py'); print(m['calculate']({'outer_diameter': 1, 'inner_diameter': 0.8, 'length': 2, 'quantity': 10, 'wastage_factor': 5}, {'outer_diameter': 'm', 'inner_diameter': 'm', 'length': 'm', 'quantity': 'empty', 'wastage_factor': '%'}))"

# Open the offline interactive preview
# double-click preview.html (single file, no CDN)
```

## Citation & DOI

This repository is registered under three primary DOIs:

- Zenodo: [10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952)
- Kaggle: [10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451)
- HuggingFace: [10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Reference

- Full report: https://www.supercalculator.top/insights/concrete-tube-seasonal-temperature-comparison
- MCP config example: `mcp-config.json` (stateless JSON-RPC, zero-retention)
- License: MIT © TRANSCEND DATA LLC
