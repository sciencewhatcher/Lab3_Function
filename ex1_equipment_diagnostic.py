"""Exercise 1 - Equipment Diagnostic System.

Reusable functions for validation, calculation and classification,
exception handling for invalid entries, and a decorator that records the process.
"""
import functools
import math

from student_config import LAST_NAME, SEED_NUM, FAVORITE_ARTIST

VALID_MIN, VALID_MAX = 0, 120
READING_COUNT = 10
EXECUTION_LOG = []


def record_process(func):
    """Decorator: writes START/END entries to the execution log for every call."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        EXECUTION_LOG.append(f"START {func.__name__}")
        result = func(*args, **kwargs)
        EXECUTION_LOG.append(f"END   {func.__name__}")
        return result
    return wrapper


@record_process
def generate_readings(count):
    """Student-specific readings from LAST_NAME, SEED_NUM and FAVORITE_ARTIST."""
    readings = []
    for i in range(count):
        a = ord(LAST_NAME[i % len(LAST_NAME)])
        b = ord(FAVORITE_ARTIST[i % len(FAVORITE_ARTIST)])
        value = (a + b + SEED_NUM * 5 + i * 7) % 140
        readings.append("SENSOR_ERR" if i % 5 == 4 else str(value))
    return readings


def validate_reading(raw):
    """Return a float, or raise ValueError for text / out-of-range values."""
    value = float(raw)
    if not math.isfinite(value) or not VALID_MIN <= value <= VALID_MAX:
        raise ValueError(f"{raw} is outside {VALID_MIN}-{VALID_MAX}")
    return value


def calculate_statistics(values):
    return {
        "count": len(values),
        "average": sum(values) / len(values),
        "minimum": min(values),
        "maximum": max(values),
    }


def classify_condition(average):
    if average < 40:
        return "UNDER-PERFORMING"
    elif average <= 80:
        return "NORMAL"
    return "OVERLOAD"


@record_process
def run_diagnostics(raw_readings):
    valid, invalid = [], []
    for number, raw in enumerate(raw_readings, 1):
        try:
            valid.append(validate_reading(raw))
        except ValueError as error:
            invalid.append((number, raw, str(error)))
    return valid, invalid


def main():
    raw_readings = generate_readings(READING_COUNT)
    print("Generated Equipment Data:", raw_readings)

    valid, invalid = run_diagnostics(raw_readings)
    print("\nValidation Results:")
    print("  Valid  :", [f"{v:g}" for v in valid])
    for number, raw, reason in invalid:
        print(f"  Invalid: reading {number} ({raw!r}) -> {reason}")

    print("\nDiagnostic Results:")
    if valid:
        stats = calculate_statistics(valid)
        condition = classify_condition(stats["average"])
        print(f"  Average: {stats['average']:.2f}")
        print(f"  Min/Max: {stats['minimum']:g} / {stats['maximum']:g}")
        print(f"  Condition: {condition}")
    else:
        stats, condition = None, "NO VALID DATA"
        print("  No valid readings to analyze.")

    print("\nExecution Log:")
    for line in EXECUTION_LOG:
        print("  ", line)

    print("\n" + "=" * 44)
    print(f"Student   : {LAST_NAME} | SEED_NUM {SEED_NUM} | {FAVORITE_ARTIST}")
    print(f"Readings  : {len(raw_readings)} (valid {len(valid)}, invalid {len(invalid)})")
    print(f"Condition : {condition}")
    print("=" * 44)


if __name__ == "__main__":
    main()
