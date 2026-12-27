[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | **Español**

# De 0 a 374,281 m³: un mismo tubo de hormigón, cuatro conjuntos de parámetros estacionales, una brecha de volumen de 374×

[![Domain](https://img.shields.io/badge/domain-Construction-%26-Civil-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CO-02-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite o descargue este repositorio mediante los tres DOI registrados arriba.

**Los conjuntos de invierno e intertemporada activan un límite inválido (diámetro interior > diámetro exterior) y devuelven cero; solo los conjuntos de verano y temperatura extrema producen volúmenes reales.**

| Campo | Valor |
| --- | --- |
| Tipo de contenido | `data_trend_report` (trend) |
| Dominio | Construction & Civil / 建筑与土木 (`CO`) |
| Subcategoría | Concrete Structures / 混凝土结构 (`CO-02`) |
| Calculadoras relacionadas | 2 |
| ID del artículo | `TRD-00801` |
| Licencia | MIT © TRANSCEND DATA LLC |

## Conclusiones clave

> De cuatro conjuntos de parámetros estacionales/temperatura, dos devuelven volumen cero porque el diámetro interior supera el exterior, mientras que los dos válidos van de 126,292 m³ a 374,281 m³ — la brecha refleja límites de validez de parámetros, no solo la temperatura.

### Preguntas respondidas en el informe completo

- **¿Por qué los conjuntos de invierno e intertemporada devuelven volumen cero?**
- **¿La brecha de 0 a 374,281 m³ significa que la temperatura afecta drásticamente el volumen?**
- **¿Se puede usar directamente el volumen de 374,281 m³ del conjunto de temperatura extrema para presupuestar?**
- **¿Cómo evitar el volumen cero?**

## Matriz de fórmulas y parámetros

### Entradas

| Calculadora | Clave de entrada | Tipo | Valor por defecto | Unidad | Unidades permitidas |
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

### Salidas

| Calculadora | Clave de salida | Unidad | Precisión | Salida principal |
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

### Fórmulas principales (extraídas de los pasos en src/)

| Calculadora | Fórmula |
| --- | --- |
| `concrete-tube--co-1055` | — |
| `co-02-007--co-1194` | — |

## Calculadoras relacionadas

Cada calculadora inferior es una implementación real sin dependencias externas en `src/`.

- **[Estimador de hormigón - Tubo](https://www.supercalculator.top/es/calc/concrete-tube--co-1055)** — `CO-1055` / `concrete-tube--co-1055`
  - Entradas: outer_diameter (m), inner_diameter (m), length (m), quantity (empty), wastage_factor (%)
  - Salidas: wall_thickness (m), single_volume (m³), total_volume (m³), total_volume_with_wastage (m³)
  - Referencia normativa: `REF-CO-02` · Código fuente: `src/concrete-tube--co-1055.js`, `src/concrete-tube--co-1055.py`
- **[Losa en voladizo · Verificación de flecha](https://www.supercalculator.top/es/calc/co-02-007--co-1194)** — `CO-1194` / `co-02-007--co-1194`
  - Entradas: cantilever_length (mm), slab_thickness (mm), slab_width (mm), cover_thickness (mm), rebar_diameter (mm), rebar_area (mm²/m), dead_load (kN/m²), live_load (kN/m²), quasi_permanent_factor (-), long_term_coefficient (-), concrete_grade (-)
  - Salidas: deflection (mm), deflection_limit (mm), utilization_ratio (-), short_term_stiffness (N·mm²), long_term_stiffness (N·mm²), rebar_stress (N/mm²), psi_coefficient (-)
  - Referencia normativa: `REF-CO-02` · Código fuente: `src/co-02-007--co-1194.js`, `src/co-02-007--co-1194.py`

## Estructura del repositorio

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

## Informe completo

- Informe completo (informe de comparación de datos): [https://www.supercalculator.top/es/insights/concrete-tube-seasonal-temperature-comparison](https://www.supercalculator.top/es/insights/concrete-tube-seasonal-temperature-comparison)

## Ejecución rápida

```bash
# Ejecutar todas las calculadoras con sus sample_cases
node src/run_all.js

# Una calculadora (Node, CommonJS)
node -e 'const {calculate}=require("./src/concrete-tube--co-1055.js"); console.log(calculate({"outer_diameter":1,"inner_diameter":0.8,"length":2,"quantity":10,"wastage_factor":5}, {"outer_diameter":"m","inner_diameter":"m","length":"m","quantity":"empty","wastage_factor":"%"}));'

# Una calculadora (Python)
python -c "import runpy; m=runpy.run_path('src/concrete-tube--co-1055.py'); print(m['calculate']({'outer_diameter': 1, 'inner_diameter': 0.8, 'length': 2, 'quantity': 10, 'wastage_factor': 5}, {'outer_diameter': 'm', 'inner_diameter': 'm', 'length': 'm', 'quantity': 'empty', 'wastage_factor': '%'}))"
```

## Cita y DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licencia

MIT © TRANSCEND DATA LLC. Véase LICENSE.
