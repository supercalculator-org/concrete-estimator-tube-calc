[English](README.md) | **简体中文** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0 到 374.281 m³：同一根混凝土管，4 组季节参数跑出 374 倍体积鸿沟

[![Domain](https://img.shields.io/badge/domain-Construction-%26-Civil-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CO-02-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可通过上方三个已注册 DOI 引用或下载本仓库。

**冬季与过渡季参数因内径大于外径触发无效边界、体积归零；夏季与极端气温工况才跑出真实体积。**

| 项目 | 值 |
| --- | --- |
| 内容类型 | `data_trend_report` (trend) |
| 所属领域 | Construction & Civil / 建筑与土木 (`CO`) |
| 二级子类 | Concrete Structures / 混凝土结构 (`CO-02`) |
| 关联算子 | 2 |
| 文章 ID | `TRD-00801` |
| 许可证 | MIT © TRANSCEND DATA LLC |

## 核心结论

> 4 组季节/温度参数中，2 组因内径大于外径导致体积归零，2 组有效工况体积从 126.292 m³ 跃升至 374.281 m³——差异本质是参数有效性边界，而非单纯温度效应。

### 完整报告中的高频问题

- **为什么冬季/低温和过渡季基准的体积是 0？**
- **0 ~ 374.281 m³ 的跨度是否意味着季节温度对体积影响巨大？**
- **极端气温工况的 374.281 m³ 可以直接用于工程报价吗？**
- **如何避免体积归零？**

## 公式与参数对照表

### 输入参数

| 算子 | 入参键 | 类型 | 默认值 | 单位 | 允许单位 |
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

### 输出结果

| 算子 | 出参键 | 单位 | 精度 | 主输出 |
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

### 核心公式（摘自 src/ 分步计算）

| 算子 | 公式 |
| --- | --- |
| `concrete-tube--co-1055` | — |
| `co-02-007--co-1194` | — |

## 关联算子列表

下列算子均在 `src/` 中提供真实、零外部依赖的实现。

- **[混凝土圆管用量估算器](https://www.supercalculator.top/zh-cn/calc/concrete-tube--co-1055)** — `CO-1055` / `concrete-tube--co-1055`
  - 输入参数: outer_diameter (m), inner_diameter (m), length (m), quantity (empty), wastage_factor (%)
  - 输出结果: wall_thickness (m), single_volume (m³), total_volume (m³), total_volume_with_wastage (m³)
  - 标准依据: `REF-CO-02` · 源码: `src/concrete-tube--co-1055.js`, `src/concrete-tube--co-1055.py`
- **[悬挑板 · 挠度验算](https://www.supercalculator.top/zh-cn/calc/co-02-007--co-1194)** — `CO-1194` / `co-02-007--co-1194`
  - 输入参数: cantilever_length (mm), slab_thickness (mm), slab_width (mm), cover_thickness (mm), rebar_diameter (mm), rebar_area (mm²/m), dead_load (kN/m²), live_load (kN/m²), quasi_permanent_factor (-), long_term_coefficient (-), concrete_grade (-)
  - 输出结果: deflection (mm), deflection_limit (mm), utilization_ratio (-), short_term_stiffness (N·mm²), long_term_stiffness (N·mm²), rebar_stress (N/mm²), psi_coefficient (-)
  - 标准依据: `REF-CO-02` · 源码: `src/co-02-007--co-1194.js`, `src/co-02-007--co-1194.py`

## 仓库结构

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

## 完整报告

- 完整报告 (数据对比报告): [https://www.supercalculator.top/zh-cn/insights/concrete-tube-seasonal-temperature-comparison](https://www.supercalculator.top/zh-cn/insights/concrete-tube-seasonal-temperature-comparison)

## 快速运行

```bash
# 用 sample_cases 串联运行全部算子
node src/run_all.js

# 单个算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/concrete-tube--co-1055.js"); console.log(calculate({"outer_diameter":1,"inner_diameter":0.8,"length":2,"quantity":10,"wastage_factor":5}, {"outer_diameter":"m","inner_diameter":"m","length":"m","quantity":"empty","wastage_factor":"%"}));'

# 单个算子（Python）
python -c "import runpy; m=runpy.run_path('src/concrete-tube--co-1055.py'); print(m['calculate']({'outer_diameter': 1, 'inner_diameter': 0.8, 'length': 2, 'quantity': 10, 'wastage_factor': 5}, {'outer_diameter': 'm', 'inner_diameter': 'm', 'length': 'm', 'quantity': 'empty', 'wastage_factor': '%'}))"
```

## 引用与 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 许可证

MIT © TRANSCEND DATA LLC. 详见 LICENSE。
