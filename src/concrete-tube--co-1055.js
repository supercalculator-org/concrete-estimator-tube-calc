/* eslint-disable */
// Auto-exported from items_workspaces/CO-1055.json -> implementation.js_code
// Calculator CO-1055 | slug concrete-tube--co-1055 | https://www.supercalculator.top/calc/concrete-tube--co-1055
// Standard ref: REF-CO-02
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const steps = [];
  const PI = Math.PI;
  const g = (k, d) => (inputs && inputs[k] !== undefined && inputs[k] !== null) ? Number(inputs[k]) : d;
  const u = (k, d) => (units && units[k]) ? units[k] : d;

  const od_raw = g('outer_diameter', 1.0);
  const id_raw = g('inner_diameter', 0.8);
  const len_raw = g('length', 2.0);
  const qty = g('quantity', 1);
  const wast = g('wastage_factor', 5);

  const LF = { m:1.0, cm:0.01, mm:0.001, in:0.0254, ft:0.3048, yd:0.9144 };
  const fOd = LF[u('outer_diameter','m')] || 1.0;
  const fId = LF[u('inner_diameter','m')] || 1.0;
  const fLen = LF[u('length','m')] || 1.0;

  const D = od_raw * fOd;
  const d = id_raw * fId;
  const L = len_raw * fLen;

  steps.push({ step_no:1, key:'unit_normalization', formula:'X_si = X_raw × f_unit', substituted:`D=${D.toFixed(4)}m, d=${d.toFixed(4)}m, L=${L.toFixed(4)}m`, value:D, unit:'m' });

  if (!(D > 0) || !(L > 0) || d < 0 || d >= D) {
    return { outputs:{ wall_thickness:0, single_volume:0, total_volume:0, total_volume_with_wastage:0 }, steps, status:'critical', triggered_threshold_index:2 };
  }

  const t = (D - d) / 2;
  steps.push({ step_no:2, key:'wall_thickness', formula:'t = (D - d) / 2', substituted:`(${D.toFixed(4)} - ${d.toFixed(4)}) / 2`, value:t, unit:'m' });

  const V1 = PI * L * (D*D - d*d) / 4;
  steps.push({ step_no:3, key:'single_volume', formula:'V1 = π·L·(D² - d²)/4', substituted:`π×${L.toFixed(4)}×(${D.toFixed(4)}²-${d.toFixed(4)}²)/4`, value:V1, unit:'m³' });

  const Vt = V1 * qty;
  steps.push({ step_no:4, key:'total_volume', formula:'Vt = V1 × n', substituted:`${V1.toFixed(6)} × ${qty}`, value:Vt, unit:'m³' });

  const Vw = Vt * (1 + wast/100);
  steps.push({ step_no:5, key:'total_volume_with_wastage', formula:'Vw = Vt × (1 + w/100)', substituted:`${Vt.toFixed(6)} × (1+${wast}/100)`, value:Vw, unit:'m³' });

  const ratio = t / D;
  let status = 'safe', trig = 0;
  if (ratio < 0.05) { status='warning'; trig=1; }
  if (ratio < 0.02) { status='critical'; trig=2; }

  return { outputs:{ wall_thickness:t, single_volume:V1, total_volume:Vt, total_volume_with_wastage:Vw }, steps, status, triggered_threshold_index:trig };
}

module.exports = { calculate };
