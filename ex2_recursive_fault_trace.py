"""Exercise 2 - Recursive Fault Trace.

The fault code is reduced by recursion (sum of its digits) until it reaches the
base condition: a single-digit code.
"""
from student_config import LAST_NAME, SEED_NUM, FAVORITE_ARTIST

FAULT_MEANINGS = {
    0: "No fault",
    1: "Power supply fault",
    2: "Signal path fault",
    3: "Sensor calibration fault",
    4: "Memory / storage fault",
    5: "Communication fault",
    6: "Thermal fault",
    7: "Firmware fault",
    8: "Actuator fault",
    9: "Critical system fault",
}


def generate_fault_code():
    """Unique numeric code from the surname, SEED_NUM and favorite artist."""
    return sum(ord(c) for c in LAST_NAME + FAVORITE_ARTIST) * (SEED_NUM + 1) + SEED_NUM


def trace_fault(code, level=1, history=None):
    """Recursive step: record this level, stop at the base condition, otherwise go deeper."""
    history = [] if history is None else history
    history.append((level, code))
    if code < 10:                                   # base condition
        return history
    next_code = sum(int(d) for d in str(code))      # reduce the problem
    return trace_fault(next_code, level + 1, history)


def main():
    fault_code = generate_fault_code()
    print("Generated Fault Data:")
    print(f"  Surname={LAST_NAME}  SEED_NUM={SEED_NUM}  Artist={FAVORITE_ARTIST}")
    print(f"  Fault Code = {fault_code}")

    history = trace_fault(fault_code)
    calls = len(history)

    print("\nRecursive Trace:")
    for level, code in history:
        marker = "  <- base condition reached" if code < 10 else ""
        print(f"  Level {level}: {code}{marker}")

    final_code = history[-1][1]
    print(f"\nNumber of Recursive Calls: {calls}")

    print("\nExecution Log:")
    print(f"   trace_fault() started with {fault_code}")
    print(f"   trace_fault() stopped after {calls} call(s) at code {final_code}")

    print("\n" + "=" * 44)
    print(f"Fault Code     : {fault_code}")
    print(f"Recursive Calls: {calls}")
    print(f"Final Code     : {final_code}")
    print(f"Diagnosis      : {FAULT_MEANINGS[final_code]}")
    print("=" * 44)


if __name__ == "__main__":
    main()
