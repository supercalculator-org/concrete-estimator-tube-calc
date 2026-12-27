# Auto-exported from items_workspaces/CO-1194.json -> implementation.python_code
# Calculator CO-1194 | slug co-02-007--co-1194 | https://www.supercalculator.top/calc/co-02-007--co-1194
# Standard ref: REF-CO-02
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math


def calculate(inputs: dict, units: dict) -> dict:
    I = inputs if isinstance(inputs, dict) else {}
    U = units if isinstance(units, dict) else {}

    def to_num(v, d):
        if v is None or v == '':
            return d
        try:
            x = float(v)
        except (TypeError, ValueError):
            return d
        return x if math.isfinite(x) else d

    def get_v(k, d):
        return to_num(I.get(k, d), d)

    def get_u(k, d):
        u = U.get(k, d)
        if u is None or u == '':
            return d
        return u

    def sig(x):
        try:
            xf = float(x)
        except (TypeError, ValueError):
            return 0.0
        if not math.isfinite(xf):
            return 0.0
        return float(format(xf, '.10g'))

    LEN = {'mm': 1.0, 'cm': 10.0, 'm': 1000.0, 'in': 25.4, 'ft': 304.8}
    AREA = {'mm²/m': 1.0, 'mm2/m': 1.0, 'cm²/m': 100.0, 'cm2/m': 100.0}
    PRESS = {'kN/m²': 1.0, 'kN/m2': 1.0, 'kPa': 1.0, 'N/mm²': 1000.0, 'N/mm2': 1000.0, 'MPa': 1000.0}

    L = get_v('cantilever_length', 1500.0) * LEN.get(get_u('cantilever_length', 'mm'), 1.0)
    h = get_v('slab_thickness', 110.0) * LEN.get(get_u('slab_thickness', 'mm'), 1.0)
    b = get_v('slab_width', 1000.0) * LEN.get(get_u('slab_width', 'mm'), 1.0)
    cv = get_v('cover_thickness', 20.0) * LEN.get(get_u('cover_thickness', 'mm'), 1.0)
    db = get_v('rebar_diameter', 10.0) * LEN.get(get_u('rebar_diameter', 'mm'), 1.0)
    As = get_v('rebar_area', 393.0) * AREA.get(get_u('rebar_area', 'mm²/m'), 1.0)
    gk = get_v('dead_load', 3.5) * PRESS.get(get_u('dead_load', 'kN/m²'), 1.0)
    qk = get_v('live_load', 2.5) * PRESS.get(get_u('live_load', 'kN/m²'), 1.0)

    psi_q = min(1.0, max(0.0, get_v('quasi_permanent_factor', 0.5)))
    theta = max(1.0, get_v('long_term_coefficient', 2.0))

    grade = I.get('concrete_grade')
    if grade is None or grade == '':
        grade = 'C30'
    grade = str(grade)

    CONC = {
        'C25': {'fc': 11.9, 'ftk': 1.78, 'Ec': 28000.0},
        'C30': {'fc': 14.3, 'ftk': 2.01, 'Ec': 30000.0},
        'C35': {'fc': 16.7, 'ftk': 2.20, 'Ec': 31500.0},
        'C40': {'fc': 19.1, 'ftk': 2.39, 'Ec': 32500.0}
    }
    cc = CONC.get(grade, CONC['C30'])
    Es = 200000.0

    h0 = h - cv - db / 2.0
    steps = []
    steps.append({
        'step_no': 1,
        'key': 'geometry',
        'formula': 'h0 = h - c - d/2',
        'substituted': 'h=' + str(sig(h)) + ' mm, c=' + str(sig(cv)) + ' mm, d=' + str(sig(db)) + ' mm',
        'value': sig(h0),
        'unit': 'mm'
    })

    if L <= 0 or h <= 0 or b <= 0 or As <= 0 or h0 <= 5 or cc['Ec'] <= 0:
        return {
            'outputs': {
                'deflection': 0.0,
                'deflection_limit': 0.0,
                'utilization_ratio': 0.0,
                'short_term_stiffness': 0.0,
                'long_term_stiffness': 0.0,
                'rebar_stress': 0.0,
                'psi_coefficient': 0.0
            },
            'steps': steps,
            'status': 'critical',
            'triggered_threshold_index': 2
        }

    Lm = L / 1000.0
    q_std = gk + qk
    q_perm = gk + psi_q * qk
    steps.append({
        'step_no': 2,
        'key': 'load_combination',
        'formula': 'q_k_total = g_k + q_k ; q_perm = g_k + psi_q·q_k',
        'substituted': 'g_k=' + str(sig(gk)) + ', q_k=' + str(sig(qk)) + ', psi_q=' + str(sig(psi_q)),
        'value': sig(q_perm),
        'unit': 'kN/m²'
    })

    Mk = q_std * Lm * Lm / 2.0
    Mq = q_perm * Lm * Lm / 2.0
    steps.append({
        'step_no': 3,
        'key': 'bending_moment',
        'formula': 'M = q·L²/2',
        'substituted': 'M_k=' + str(sig(Mk)) + ' kN·m/m, M_q=' + str(sig(Mq)) + ' kN·m/m',
        'value': sig(Mq),
        'unit': 'kN·m/m'
    })

    sigma_s = (Mq * 1e6) / (0.87 * h0 * As)
    steps.append({
        'step_no': 4,
        'key': 'steel_stress',
        'formula': 'sigma_s = M_q/(0.87·h0·A_s)',
        'substituted': 'M_q=' + str(sig(Mq * 1e6)) + ' N·mm/m, h0=' + str(sig(h0)) + ' mm, A_s=' + str(sig(As)) + ' mm²/m',
        'value': sig(sigma_s),
        'unit': 'N/mm²'
    })

    rho_te = As / (0.5 * b * h)
    psi = 1.1 - (0.65 * cc['ftk']) / (rho_te * sigma_s)
    if not math.isfinite(psi):
        psi = 1.0
    psi = min(1.0, max(0.2, psi))
    steps.append({
        'step_no': 5,
        'key': 'psi_coefficient',
        'formula': 'psi = 1.1 - 0.65·f_tk/(rho_te·sigma_s), clamp[0.2,1.0]',
        'substituted': 'f_tk=' + str(sig(cc['ftk'])) + ' N/mm², rho_te=' + str(sig(rho_te)),
        'value': sig(psi),
        'unit': ''
    })

    alpha_e = Es / cc['Ec']
    rho = As / (b * h0)
    denom = 1.15 * psi + 0.2 + 6.0 * alpha_e * rho
    Bs = (Es * As * h0 * h0) / denom
    if not math.isfinite(Bs) or Bs <= 0:
        Bs = 1e-9
    steps.append({
        'step_no': 6,
        'key': 'short_term_stiffness',
        'formula': 'B_s = E_s·A_s·h0²/(1.15·psi + 0.2 + 6·alpha_E·rho)',
        'substituted': 'alpha_E=' + str(sig(alpha_e)) + ', rho=' + str(sig(rho)),
        'value': sig(Bs),
        'unit': 'N·mm²'
    })

    Bl = Bs
    denom_b = Mq * (theta - 1.0) + Mk
    if denom_b > 0 and Mk > 0:
        Bl = (Mk / denom_b) * Bs
    if not math.isfinite(Bl) or Bl <= 0:
        Bl = Bs
    steps.append({
        'step_no': 7,
        'key': 'long_term_stiffness',
        'formula': 'B = M_k·B_s/[M_q·(theta-1) + M_k]',
        'substituted': 'M_k=' + str(sig(Mk)) + ', M_q=' + str(sig(Mq)) + ', theta=' + str(sig(theta)),
        'value': sig(Bl),
        'unit': 'N·mm²'
    })

    q_line = q_perm * 1e-3 * b
    f = (q_line * math.pow(L, 4)) / (8.0 * Bl)
    f_lim = L / 100.0
    steps.append({
        'step_no': 8,
        'key': 'deflection',
        'formula': 'f = q·L⁴/(8·B)',
        'substituted': 'q=' + str(sig(q_line)) + ' N/mm, L=' + str(sig(L)) + ' mm, B=' + str(sig(Bl)) + ' N·mm²',
        'value': sig(f),
        'unit': 'mm'
    })

    ratio = (f / f_lim) if (f_lim > 0 and math.isfinite(f)) else 0.0
    steps.append({
        'step_no': 9,
        'key': 'utilization',
        'formula': 'ratio = f/[f] , [f] = L/100',
        'substituted': '[f]=' + str(sig(f_lim)) + ' mm',
        'value': sig(ratio),
        'unit': ''
    })

    status = 'safe'
    tidx = 0
    if ratio > 1.0:
        status = 'critical'
        tidx = 2
    elif ratio >= 0.8:
        status = 'warning'
        tidx = 1

    return {
        'outputs': {
            'deflection': sig(f),
            'deflection_limit': sig(f_lim),
            'utilization_ratio': sig(ratio),
            'short_term_stiffness': sig(Bs),
            'long_term_stiffness': sig(Bl),
            'rebar_stress': sig(sigma_s),
            'psi_coefficient': sig(psi)
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': tidx
    }


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'cantilever_length': 1500, 'slab_thickness': 110, 'slab_width': 1000, 'cover_thickness': 20, 'rebar_diameter': 10, 'rebar_area': 393, 'dead_load': 3.5, 'live_load': 2.5, 'quasi_permanent_factor': 0.5, 'long_term_coefficient': 2, 'concrete_grade': 'C30'}, {'cantilever_length': 'mm', 'slab_thickness': 'mm', 'slab_width': 'mm', 'cover_thickness': 'mm', 'rebar_diameter': 'mm', 'rebar_area': 'mm²/m', 'dead_load': 'kN/m²', 'live_load': 'kN/m²'}), ensure_ascii=False, indent=2))
