"""Synthetic pack-to-cabin harmonic demonstration. Standard library only.

The static G1 screen remains a separate prerequisite. This module cannot
approve a stack, alter a source, or release a publication.
"""
import hashlib
import json
import math

STACKS = {
    'L': {'id': 'STACK-L', 'revision': '01',
          'layout_id': 597, 'bracket_mass_g': 155.68898968383712,
          'support_id': 'SUP-L', 'support_revision': '01',
          'support_k_N_m': 1400000.0, 'support_c_Ns_m': 850.0},
    'I': {'id': 'STACK-I', 'revision': '01',
          'layout_id': 682, 'bracket_mass_g': 162.63107090312144,
          'support_id': 'SUP-I', 'support_revision': '01',
          'support_k_N_m': 400000.0, 'support_c_Ns_m': 700.0},
}

INTERFACES = {
    'STD': {'id': 'CAB-STD', 'revision': '01', 'floor_modal_mass_kg': 60.0,
            'floor_k_N_m': 4000000.0, 'floor_c_Ns_m': 2200.0},
    'ISO': {'id': 'CAB-ISO', 'revision': '01', 'floor_modal_mass_kg': 60.0,
            'floor_k_N_m': 4000000.0, 'floor_c_Ns_m': 11000.0},
}

MODEL = {
    'id': 'VIB-2DOF-21-50', 'revision': '01',
    'pack_mass_kg': 20.0, 'force_rms_N': 5.0,
    'frequencies_hz': list(range(45, 76)),
    'sensor': 'FLOOR-P01-Z', 'metric': 'unweighted_acceleration_rms_m_s2',
}

REQUIREMENT = {
    'id': 'REQ-COMF-21-50-001', 'revision': '01',
    'limit_m_s2': 0.250, 'amplitude_allowance_fraction': 0.10,
    'required_hz': list(range(45, 76)), 'force_rms_N': 5.0,
    'sensor': 'FLOOR-P01-Z', 'metric': 'unweighted_acceleration_rms_m_s2',
}


def _digest(obj):
    raw = json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False)
    return hashlib.sha256(raw.encode('utf-8')).hexdigest()


def _positive(obj, *keys):
    for key in keys:
        v = obj.get(key)
        if type(v) not in (int, float) or not math.isfinite(v) or v <= 0:
            raise ValueError(f'Invalid positive quantity {key}')


def _identity(obj):
    for key in ('id', 'revision'):
        if not isinstance(obj.get(key), str) or not obj[key].strip():
            raise ValueError(f'Missing source {key}')


def response(stack, interface, model=MODEL):
    """Solve the two coupled vertical coordinates, one RMS phasor per tone."""
    for obj in (stack, interface, model):
        _identity(obj)
    _positive(stack, 'bracket_mass_g', 'support_k_N_m', 'support_c_Ns_m')
    _positive(interface, 'floor_modal_mass_kg', 'floor_k_N_m', 'floor_c_Ns_m')
    _positive(model, 'pack_mass_kg', 'force_rms_N')
    frequencies = model.get('frequencies_hz')
    if not isinstance(frequencies, list) or not frequencies or any(
        type(f) is not int or f <= 0 for f in frequencies
    ) or frequencies != sorted(set(frequencies)):
        raise ValueError('Missing, duplicate or invalid operating points')
    if (model.get('sensor'), model.get('metric')) != (
            'FLOOR-P01-Z', 'unweighted_acceleration_rms_m_s2'):
        raise ValueError('Unsupported sensor or measurement')
    m = model['pack_mass_kg'] + stack['bracket_mass_g'] / 1000.0
    M = interface['floor_modal_mass_kg']
    F = model['force_rms_N']
    rows = []
    for f in frequencies:
        w = math.tau * f
        q = complex(stack['support_k_N_m'], w * stack['support_c_Ns_m'])
        p = complex(interface['floor_k_N_m'], w * interface['floor_c_Ns_m'])
        a, b = q - m * w**2, q + p - M * w**2
        det = a * b - q**2
        if not math.isfinite(abs(det)) or not det:
            raise ArithmeticError('Degenerate dynamic stiffness')
        xp, xf = F * b / det, F * q / det
        residual = max(abs(a*xp - q*xf - F), abs(b*xf - q*xp)) / F
        acc = w**2 * abs(xf)
        if not math.isfinite(acc) or not math.isfinite(residual) or residual > 1e-10:
            raise ArithmeticError('Harmonic equilibrium check failed')
        rows.append({'point_id': f'OP-{f}', 'frequency_hz': f, 'accel_rms_m_s2': acc,
                     'relative_residual': residual})
    return {'stack_id': stack['id'], 'stack_revision': stack['revision'],
            'layout_id': stack['layout_id'], 'interface_id': interface['id'],
            'interface_revision': interface['revision'], 'model_id': model['id'],
            'model_revision': model['revision'], 'sensor': model['sensor'],
            'metric': model['metric'], 'force_rms_N': F,
            'context_sha256': _digest([stack, interface, model]), 'points': rows}


def evaluate(raw, requirement=REQUIREMENT):
    """Apply the synthetic decision rule to a fully populated response."""
    _identity(requirement)
    _positive(requirement, 'limit_m_s2', 'force_rms_N')
    for key in ('sensor', 'metric', 'force_rms_N'):
        if not raw.get(key) or raw[key] != requirement.get(key):
            raise ValueError('Requirement mismatch for ' + key)
    expected = requirement.get('required_hz')
    if not expected or [p['frequency_hz'] for p in raw['points']] != expected:
        raise ValueError('Incomplete operating-point coverage')
    margin = requirement.get('amplitude_allowance_fraction')
    if type(margin) not in (int, float) or not math.isfinite(margin) or margin < 0:
        raise ValueError('Invalid amplitude allowance')
    limit = requirement['limit_m_s2']
    points = []
    for r in raw['points']:
        _positive(r, 'accel_rms_m_s2')
        upper = r['accel_rms_m_s2'] * (1.0 + margin)
        if not math.isfinite(upper):
            raise ValueError('Invalid upper acceleration')
        points.append(dict(r, upper_m_s2=upper, margin_m_s2=limit-upper,
                           verdict='PASS' if upper <= limit else 'FAIL'))
    worst = max(points, key=lambda x: x['upper_m_s2'])
    return dict(raw, points=points, requirement_id=requirement['id'],
                requirement_revision=requirement['revision'],
                requirement_sha256=_digest(requirement), limit_m_s2=limit,
                governing_point=worst['point_id'], governing_hz=worst['frequency_hz'],
                worst_upper_m_s2=worst['upper_m_s2'], margin_m_s2=worst['margin_m_s2'],
                failed_points=sum(r['verdict']=='FAIL' for r in points),
                verdict=worst['verdict'])


def assess(stack, interface, requirement=REQUIREMENT, model=MODEL):
    return evaluate(response(stack, interface, model), requirement)


if __name__ == '__main__':
    for s in STACKS.values():
        for i in INTERFACES.values():
            outcome = assess(s, i)
            print(json.dumps({key: value for key, value in outcome.items() if key != 'points'}))
