# Auto-exported from items_workspaces/CO-1055.json -> implementation.python_code
# Calculator CO-1055 | slug concrete-tube--co-1055 | https://www.supercalculator.top/calc/concrete-tube--co-1055
# Standard ref: REF-CO-02
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    steps = []
    PI = math.pi
    inputs = inputs or {}
    units = units or {}

    def g(k, d):
        v = inputs.get(k, d)
        try:
            return float(v)
        except (TypeError, ValueError):
            return float(d)

    def uf(k, d):
        return units.get(k, d)

    od_raw = g('outer_diameter', 1.0)
    id_raw = g('inner_diameter', 0.8)
    len_raw = g('length', 2.0)
    qty = g('quantity', 1)
    wast = g('wastage_factor', 5)

    LF = {'m':1.0,'cm':0.01,'mm':0.001,'in':0.0254,'ft':0.3048,'yd':0.9144}
    fOd = LF.get(uf('outer_diameter','m'), 1.0)
    fId = LF.get(uf('inner_diameter','m'), 1.0)
    fLen = LF.get(uf('length','m'), 1.0)

    D = od_raw * fOd
    d = id_raw * fId
    L = len_raw * fLen

    steps.append({'step_no':1,'key':'unit_normalization','formula':'X_si = X_raw * f_unit','substituted':f'D={D:.4f}m, d={d:.4f}m, L={L:.4f}m','value':D,'unit':'m'})

    if not (D > 0) or not (L > 0) or d < 0 or d >= D:
        return {'outputs':{'wall_thickness':0.0,'single_volume':0.0,'total_volume':0.0,'total_volume_with_wastage':0.0},'steps':steps,'status':'critical','triggered_threshold_index':2}

    t = (D - d) / 2.0
    steps.append({'step_no':2,'key':'wall_thickness','formula':'t = (D - d) / 2','substituted':f'({D:.4f} - {d:.4f}) / 2','value':t,'unit':'m'})

    V1 = PI * L * (D*D - d*d) / 4.0
    steps.append({'step_no':3,'key':'single_volume','formula':'V1 = pi*L*(D^2 - d^2)/4','substituted':f'pi*{L:.4f}*({D:.4f}^2-{d:.4f}^2)/4','value':V1,'unit':'m^3'})

    Vt = V1 * qty
    steps.append({'step_no':4,'key':'total_volume','formula':'Vt = V1 * n','substituted':f'{V1:.6f} * {qty}','value':Vt,'unit':'m^3'})

    Vw = Vt * (1 + wast/100.0)
    steps.append({'step_no':5,'key':'total_volume_with_wastage','formula':'Vw = Vt * (1 + w/100)','substituted':f'{Vt:.6f} * (1+{wast}/100)','value':Vw,'unit':'m^3'})

    ratio = t / D
    status = 'safe'
    trig = 0
    if ratio < 0.05:
        status = 'warning'
        trig = 1
    if ratio < 0.02:
        status = 'critical'
        trig = 2

    return {'outputs':{'wall_thickness':t,'single_volume':V1,'total_volume':Vt,'total_volume_with_wastage':Vw},'steps':steps,'status':status,'triggered_threshold_index':trig}

if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'outer_diameter': 1, 'inner_diameter': 0.8, 'length': 2, 'quantity': 10, 'wastage_factor': 5}, {'outer_diameter': 'm', 'inner_diameter': 'm', 'length': 'm', 'quantity': 'empty', 'wastage_factor': '%'}), ensure_ascii=False, indent=2))
