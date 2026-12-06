"""Diagnostics module: validation, stream processing, recursion and report building."""
import math

from telemetry import (VALID_MIN, VALID_MAX, NORMAL_LOW, NORMAL_HIGH,
                       is_abnormal, to_percent, monitor)

TOLERANCE = 2   # base condition of the recursive trace


def validate_reading(raw):
    """Return a float or raise ValueError (not numeric / outside the valid range)."""
    value = float(raw)
    if not math.isfinite(value) or not VALID_MIN <= value <= VALID_MAX:
        raise ValueError(f"{raw} outside {VALID_MIN}-{VALID_MAX}")
    return value


def deviation(value):
    """How far an abnormal value is from the normal band."""
    return NORMAL_LOW - value if value < NORMAL_LOW else value - NORMAL_HIGH


@monitor
def process_stream(stream):
    """Consume the generator one reading at a time and keep only running totals."""
    stats = {"processed": 0, "valid": 0, "invalid": 0, "abnormal": 0,
             "percent_sum": 0.0, "worst": None, "invalid_log": []}
    for raw in stream:
        stats["processed"] += 1
        try:
            value = validate_reading(raw)
        except ValueError as error:
            stats["invalid"] += 1
            stats["invalid_log"].append((stats["processed"], str(error)))
            continue
        stats["valid"] += 1
        stats["percent_sum"] += to_percent(value)
        if is_abnormal(value):
            stats["abnormal"] += 1
            if stats["worst"] is None or deviation(value) > deviation(stats["worst"]):
                stats["worst"] = value
    return stats


def trace_abnormal(dev, level=1, steps=None):
    """Recursive trace: halve the deviation until it falls within TOLERANCE."""
    steps = [] if steps is None else steps
    steps.append((level, dev))
    if dev <= TOLERANCE:                      # base condition
        return steps
    return trace_abnormal(dev // 2, level + 1, steps)


def equipment_status(stats):
    if stats["valid"] == 0:
        return "NO VALID DATA"
    ratio = stats["abnormal"] / stats["valid"]
    if ratio > 0.3:
        return "CRITICAL"
    if stats["abnormal"] > 0:
        return "WARNING"
    return "NORMAL"


def build_report(stats, trace):
    """Combine every returned result into the final diagnostic report."""
    return {
        "processed": stats["processed"],
        "valid": stats["valid"],
        "invalid": stats["invalid"],
        "abnormal": stats["abnormal"],
        "average_percent": round(stats["percent_sum"] / stats["valid"], 1) if stats["valid"] else 0.0,
        "trace_depth": len(trace),
        "status": equipment_status(stats),
    }
