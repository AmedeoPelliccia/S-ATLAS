"""Exact projection of the stated precision of this CAD fixture. No CAD runtime."""
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCALE = {"mm": 2, "mm3": 6}


def fixed(raw, unit):
    """Reject extra significant places rather than rounding a failed check into range."""
    if type(raw) not in (int, float, Decimal) or unit not in SCALE:
        raise ValueError("QUANTITY_TYPE")
    value = Decimal(str(raw))
    if not value.is_finite() or abs(value) >= 10**12:
        raise ValueError("QUANTITY_RANGE")
    token = format(value or Decimal(0), f".{SCALE[unit]}f")
    if value != Decimal(token):
        raise ValueError("QUANTITY_PRECISION")
    return {"value": token, "unit": unit}


def project(before, after, key):
    """Keep local volume checks separate from the WD07 width predicates."""
    if key not in ("base", "A", "B") or set(after["width_mm"]) != {"A", "B"}:
        raise ValueError("RIB_KEYS")
    widths = {r: fixed(after["width_mm"][r], "mm") for r in ("A", "B")}
    for r, observation in widths.items():
        if observation["value"] != ("2.70" if r == key else "3.00"):
            raise ValueError("RIB_MISMATCH")
    volume = fixed(after["volume_mm3"], "mm3")
    initial = fixed(before["volume_mm3"], "mm3")
    delta = fixed(Decimal(volume["value"]) - Decimal(initial["value"]), "mm3")
    if delta["value"] != ("0.000000" if key == "base" else "-262.500000"):
        raise ValueError("VOLUME_CHANGE")
    if "delta_mm3" in after and fixed(after["delta_mm3"], "mm3") != delta:
        raise ValueError("DELTA_MISMATCH")
    return {"widths": widths, "volume": volume, "delta_volume": delta,
            "volume_scope": "SKILL_ONLY"}


def build():
    raw = (HERE / "results.json").read_bytes()
    data = json.loads(raw, parse_float=Decimal)
    result = {"format": "DES/preview-observations/1", "revision": data["revision"],
              "source_sha256": sha256(raw).hexdigest(), "release": False, "cases": {}}
    for key in ("base", "A", "B"):
        row = data[key]
        result["cases"][key] = {
            "fcstd_sha256": row["fcstd_sha256"], "step_sha256": row["step_sha256"],
            **project(data["base"], row, key)}
    return (json.dumps(result, indent=2, allow_nan=False) + "\n").encode()


if __name__ == "__main__":
    if build() != (HERE / "observations.json").read_bytes():
        raise SystemExit("Observation mismatch")
    print("Three exact projections match. Only widths enter L-BREX/0.7.")
