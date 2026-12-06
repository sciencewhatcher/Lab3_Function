"""Exercise 3 - Intelligent Equipment Monitoring Pipeline (main program).

Custom modules : student_config, telemetry, diagnostics
Generator      : telemetry.telemetry_stream
Lambda         : telemetry.is_abnormal / telemetry.to_percent
Decorator      : telemetry.monitor (on diagnostics.process_stream)
Exceptions     : diagnostics.validate_reading + try/except in process_stream
Recursion      : diagnostics.trace_abnormal
"""
from itertools import islice

from student_config import LAST_NAME, SEED_NUM, FAVORITE_ARTIST
from telemetry import telemetry_stream, NORMAL_LOW, NORMAL_HIGH
from diagnostics import process_stream, trace_abnormal, deviation, build_report

STREAM_LENGTH = 24


def main():
    print("Student-Specific Inputs:")
    print(f"  LAST_NAME={LAST_NAME}  SEED_NUM={SEED_NUM}  FAVORITE_ARTIST={FAVORITE_ARTIST}")

    print("\nGenerated Telemetry Data (first 8 of the stream):")
    print("  ", list(islice(telemetry_stream(STREAM_LENGTH), 8)))

    stats = process_stream(telemetry_stream(STREAM_LENGTH))

    print("\nValid/Invalid Results:")
    print(f"  Valid: {stats['valid']}   Invalid: {stats['invalid']}")
    for position, reason in stats["invalid_log"]:
        print(f"  Reading {position} rejected: {reason}")

    print("\nProcessed Results:")
    print(f"  Normal band: {NORMAL_LOW}-{NORMAL_HIGH}")
    print(f"  Abnormal readings: {stats['abnormal']}")
    print(f"  Worst abnormal reading: {stats['worst']}")

    print("\nRecursive Analysis:")
    if stats["worst"] is None:
        trace = []
        print("  No abnormal condition detected.")
    else:
        trace = trace_abnormal(int(deviation(stats["worst"])))
        for level, dev in trace:
            print(f"  Level {level}: deviation {dev}")

    report = build_report(stats, trace)

    print("\nFinal Diagnostic Summary:")
    print(f"  Processed readings : {report['processed']}")
    print(f"  Valid / Invalid    : {report['valid']} / {report['invalid']}")
    print(f"  Abnormal conditions: {report['abnormal']}")
    print(f"  Average (% of full scale): {report['average_percent']}")
    print(f"  Overall equipment status : {report['status']}")

    print("\nExecution Log:")
    print(f"  process_stream() called {process_stream.calls} time(s), "
          f"{process_stream.total_time * 1000:.3f} ms total")
    print(f"  Recursive trace depth: {report['trace_depth']}")

    print("\n" + "=" * 44)
    print(f"Status: {report['status']}  |  Abnormal: {report['abnormal']}  |  Invalid: {report['invalid']}")
    print("=" * 44)


if __name__ == "__main__":
    main()
