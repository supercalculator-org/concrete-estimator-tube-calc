/* eslint-disable */
// Auto-exported from items_workspaces/CO-1194.json -> implementation.js_code
// Calculator CO-1194 | slug co-02-007--co-1194 | https://www.supercalculator.top/calc/co-02-007--co-1194
// Standard ref: REF-CO-02
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const I = (inputs && typeof inputs === 'object') ? inputs : {};
  const U = (units && typeof units === 'object') ? units : {};

  const toNum = function (v, d) {
    if (v === null || v === undefined || v === '') return d;
    const x = (typeof v === 'number') ? v : parseFloat(v);
    return Number.isFinite(x) ? x : d;
  };
  const getV = function (k, d) { return toNum(I[k], d); };
  const getU = function (k, d) {
    const u = U[k];
    return (u === null || u === undefined || u === '') ? d : u;
  };
  const sig = function (x) { return Number.isFinite(x) ? Number(x.toPrecision(10)) : 0; };

  const LEN = { mm: 1, cm: 10, m: 1000, in: 25.4, ft: 304.8 };
  const AREA = { 'mm²/m': 1, 'mm2/m': 1, 'cm²/m': 100, 'cm2/m': 100 };
  const PRESS = { 'kN/m²': 1, 'kN/m2': 1, kPa: 1, 'N/mm²': 1000, 'N/mm2': 1000, MPa: 1000 };

  const L = getV('cantilever_length', 1500) * (LEN[getU('cantilever_length', 'mm')] || 1);
  const h = getV('slab_thickness', 110) * (LEN[getU('slab_thickness', 'mm')] || 1);
  const b = getV('slab_width', 1000) * (LEN[getU('slab_width', 'mm')] || 1);
  const cv = getV('cover_thickness', 20) * (LEN[getU('cover_thickness', 'mm')] || 1);
  const db = getV('rebar_diameter', 10) * (LEN[getU('rebar_diameter', 'mm')] || 1);
  const As = getV('rebar_area', 393) * (AREA[getU('rebar_area', 'mm²/m')] || 1);
  const gk = getV('dead_load', 3.5) * (PRESS[getU('dead_load', 'kN/m²')] || 1);
  const qk = getV('live_load', 2.5) * (PRESS[getU('live_load', 'kN/m²')] || 1);
  const psiQ = Math.min(1, Math.max(0, getV('quasi_permanent_factor', 0.5)));
  const theta = Math.max(1, getV('long_term_coefficient', 2.0));
  let grade = 'C30';
  if (I['concrete_grade'] !== undefined && I['concrete_grade'] !== null && I['concrete_grade'] !== '') {
    grade = String(I['concrete_grade']);
  }

  const CONC = {
    C25: { fc: 11.9, ftk: 1.78, Ec: 28000 },
    C30: { fc: 14.3, ftk: 2.01, Ec: 30000 },
    C35: { fc: 16.7, ftk: 2.20, Ec: 31500 },
    C40: { fc: 19.1, ftk: 2.39, Ec: 32500 }
  };
  const cc = CONC[grade] || CONC.C30;
  const Es = 200000;

  const h0 = h - cv - db / 2;
  const steps = [];

  steps.push({ step_no: 1, key: 'geometry', formula: 'h0 = h - c - d/2', substituted: 'h=' + sig(h) + ' mm, c=' + sig(cv) + ' mm, d=' + sig(db) + ' mm', value: sig(h0), unit: 'mm' });

  if (!(L > 0) || !(h > 0) || !(b > 0) || !(As > 0) || !(h0 > 5) || !(cc.Ec > 0)) {
    return {
      outputs: { deflection: 0, deflection_limit: 0, utilization_ratio: 0, short_term_stiffness: 0, long_term_stiffness: 0, rebar_stress: 0, psi_coefficient: 0 },
      steps: steps,
      status: 'critical',
      triggered_threshold_index: 2
    };
  }

  const Lm = L / 1000;
  const qStd = gk + qk;
  const qPerm = gk + psiQ * qk;
  steps.push({ step_no: 2, key: 'load_combination', formula: 'q_k_total = g_k + q_k ; q_perm = g_k + psi_q·q_k', substituted: 'g_k=' + sig(gk) + ', q_k=' + sig(qk) + ', psi_q=' + sig(psiQ), value: sig(qPerm), unit: 'kN/m²' });

  const Mk = qStd * Lm * Lm / 2;
  const Mq = qPerm * Lm * Lm / 2;
  steps.push({ step_no: 3, key: 'bending_moment', formula: 'M = q·L²/2', substituted: 'M_k=' + sig(Mk) + ' kN·m/m, M_q=' + sig(Mq) + ' kN·m/m', value: sig(Mq), unit: 'kN·m/m' });

  const sigmaS = (Mq * 1e6) / (0.87 * h0 * As);
  steps.push({ step_no: 4, key: 'steel_stress', formula: 'sigma_s = M_q/(0.87·h0·A_s)', substituted: 'M_q=' + sig(Mq * 1e6) + ' N·mm/m, h0=' + sig(h0) + ' mm, A_s=' + sig(As) + ' mm²/m', value: sig(sigmaS), unit: 'N/mm²' });

  const rhoTe = As / (0.5 * b * h);
  let psi = 1.1 - (0.65 * cc.ftk) / (rhoTe * sigmaS);
  if (!Number.isFinite(psi)) psi = 1.0;
  psi = Math.min(1.0, Math.max(0.2, psi));
  steps.push({ step_no: 5, key: 'psi_coefficient', formula: 'psi = 1.1 - 0.65·f_tk/(rho_te·sigma_s), clamp[0.2,1.0]', substituted: 'f_tk=' + sig(cc.ftk) + ' N/mm², rho_te=' + sig(rhoTe), value: sig(psi), unit: '' });

  const alphaE = Es / cc.Ec;
  const rho = As / (b * h0);
  const denom = 1.15 * psi + 0.2 + (6 * alphaE * rho) / 1.0;
  let Bs = (Es * As * h0 * h0) / denom;
  if (!Number.isFinite(Bs) || Bs <= 0) Bs = 1e-9;
  steps.push({ step_no: 6, key: 'short_term_stiffness', formula: 'B_s = E_s·A_s·h0²/(1.15·psi + 0.2 + 6·alpha_E·rho)', substituted: 'alpha_E=' + sig(alphaE) + ', rho=' + sig(rho), value: sig(Bs), unit: 'N·mm²' });

  let Bl = Bs;
  const denomB = Mq * (theta - 1) + Mk;
  if (denomB > 0 && Mk > 0) Bl = (Mk / denomB) * Bs;
  if (!Number.isFinite(Bl) || Bl <= 0) Bl = Bs;
  steps.push({ step_no: 7, key: 'long_term_stiffness', formula: 'B = M_k·B_s/[M_q·(theta-1) + M_k]', substituted: 'M_k=' + sig(Mk) + ', M_q=' + sig(Mq) + ', theta=' + sig(theta), value: sig(Bl), unit: 'N·mm²' });

  const qLine = qPerm * 1e-3 * b;
  const f = (qLine * Math.pow(L, 4)) / (8 * Bl);
  const fLim = L / 100;
  steps.push({ step_no: 8, key: 'deflection', formula: 'f = q·L⁴/(8·B)', substituted: 'q=' + sig(qLine) + ' N/mm, L=' + sig(L) + ' mm, B=' + sig(Bl) + ' N·mm²', value: sig(f), unit: 'mm' });

  const ratio = (fLim > 0 && Number.isFinite(f)) ? f / fLim : 0;
  steps.push({ step_no: 9, key: 'utilization', formula: 'ratio = f/[f] , [f] = L/100', substituted: '[f]=' + sig(fLim) + ' mm', value: sig(ratio), unit: '' });

  let status = 'safe';
  let tidx = 0;
  if (ratio > 1.0) { status = 'critical'; tidx = 2; }
  else if (ratio >= 0.8) { status = 'warning'; tidx = 1; }

  return {
    outputs: {
      deflection: sig(f),
      deflection_limit: sig(fLim),
      utilization_ratio: sig(ratio),
      short_term_stiffness: sig(Bs),
      long_term_stiffness: sig(Bl),
      rebar_stress: sig(sigmaS),
      psi_coefficient: sig(psi)
    },
    steps: steps,
    status: status,
    triggered_threshold_index: tidx
  };
}

module.exports = { calculate };
