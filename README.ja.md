[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | **日本語** | [Français](README.fr.md) | [Español](README.es.md)

# 0 から 374.281 m³ へ：同じコンクリート管、4 組の季節パラメータが 374 倍の体積差を生む

[![Domain](https://img.shields.io/badge/domain-Construction-%26-Civil-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CO-02-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 上記の 3 つの登録済み DOI から本リポジトリの引用・ダウンロードができます。

**冬季と移行期のパラメータは内径が外径を超えて無効境界に達し体積ゼロ、夏季と極端気温のケースのみ実体積を算出。**

| 項目 | 値 |
| --- | --- |
| コンテンツ種別 | `data_trend_report` (trend) |
| 分野 | Construction & Civil / 建筑与土木 (`CO`) |
| サブカテゴリ | Concrete Structures / 混凝土结构 (`CO-02`) |
| 関連計算ツール | 2 |
| 記事 ID | `TRD-00801` |
| ライセンス | MIT © TRANSCEND DATA LLC |

## 主な結論

> 4 組の季節・温度パラメータのうち 2 組は内径が外径を超えたため体積ゼロ、有効な 2 組は 126.292 m³ から 374.281 m³ へ——この差は温度効果ではなくパラメータ有効性の境界を反映している。

### 本レポートで回答するよくある質問

- **冬季と移行期の体積が 0 になるのはなぜですか？**
- **0 から 374.281 m³ の差は温度が体積に大きく影響することを意味しますか？**
- **極端気温ケースの 374.281 m³ をそのまま見積に使えますか？**
- **体積ゼロを避けるには？**

## 数式・パラメータ対応表

### 入力パラメータ

| 計算ツール | 入力キー | 型 | 既定値 | 単位 | 許容単位 |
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

### 出力結果

| 計算ツール | 出力キー | 単位 | 精度 | 主出力 |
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

### 主要数式（src/ の steps から抽出）

| 計算ツール | 数式 |
| --- | --- |
| `concrete-tube--co-1055` | — |
| `co-02-007--co-1194` | — |

## 関連計算ツール一覧

以下の計算ツールは `src/` に外部依存なしの実装として収録されています。

- **[コンクリート管 用量計算機](https://www.supercalculator.top/ja/calc/concrete-tube--co-1055)** — `CO-1055` / `concrete-tube--co-1055`
  - 入力パラメータ: outer_diameter (m), inner_diameter (m), length (m), quantity (empty), wastage_factor (%)
  - 出力結果: wall_thickness (m), single_volume (m³), total_volume (m³), total_volume_with_wastage (m³)
  - 準拠規格: `REF-CO-02` · ソース: `src/concrete-tube--co-1055.js`, `src/concrete-tube--co-1055.py`
- **[片持ちスラブ・たわみ照査](https://www.supercalculator.top/ja/calc/co-02-007--co-1194)** — `CO-1194` / `co-02-007--co-1194`
  - 入力パラメータ: cantilever_length (mm), slab_thickness (mm), slab_width (mm), cover_thickness (mm), rebar_diameter (mm), rebar_area (mm²/m), dead_load (kN/m²), live_load (kN/m²), quasi_permanent_factor (-), long_term_coefficient (-), concrete_grade (-)
  - 出力結果: deflection (mm), deflection_limit (mm), utilization_ratio (-), short_term_stiffness (N·mm²), long_term_stiffness (N·mm²), rebar_stress (N/mm²), psi_coefficient (-)
  - 準拠規格: `REF-CO-02` · ソース: `src/co-02-007--co-1194.js`, `src/co-02-007--co-1194.py`

## リポジトリ構成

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

## 完全レポート

- 完全レポート (データ比較レポート): [https://www.supercalculator.top/ja/insights/concrete-tube-seasonal-temperature-comparison](https://www.supercalculator.top/ja/insights/concrete-tube-seasonal-temperature-comparison)

## クイック実行

```bash
# sample_cases で全計算ツールを連続実行
node src/run_all.js

# 単一計算ツール（Node、CommonJS）
node -e 'const {calculate}=require("./src/concrete-tube--co-1055.js"); console.log(calculate({"outer_diameter":1,"inner_diameter":0.8,"length":2,"quantity":10,"wastage_factor":5}, {"outer_diameter":"m","inner_diameter":"m","length":"m","quantity":"empty","wastage_factor":"%"}));'

# 単一計算ツール（Python）
python -c "import runpy; m=runpy.run_path('src/concrete-tube--co-1055.py'); print(m['calculate']({'outer_diameter': 1, 'inner_diameter': 0.8, 'length': 2, 'quantity': 10, 'wastage_factor': 5}, {'outer_diameter': 'm', 'inner_diameter': 'm', 'length': 'm', 'quantity': 'empty', 'wastage_factor': '%'}))"
```

## 引用と DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## ライセンス

MIT © TRANSCEND DATA LLC. LICENSE を参照。
