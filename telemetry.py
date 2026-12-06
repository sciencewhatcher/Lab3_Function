"""Telemetry module: data generation (generator), lambdas and the monitoring decorator."""
import functools
import time

from student_config import LAST_NAME, SEED_NUM, FAVORITE_ARTIST

VALID_MIN, VALID_MAX = 0, 120        # accepted range of a reading
NORMAL_LOW, NORMAL_HIGH = 20, 100    # normal operating band

# Lambda functions
is_abnormal = lambda value: value < NORMAL_LOW or value > NORMAL_HIGH
to_percent = lambda value: round(value / VALID_MAX * 100, 1)


def monitor(func):
    """Decorator: counts the calls and total run time of a processing function."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        wrapper.calls += 1
        wrapper.total_time += time.perf_counter() - start
        return result
    wrapper.calls = 0
    wrapper.total_time = 0.0
    return wrapper


def telemetry_stream(count):
    """Generator: yields one raw reading at a time, so the whole stream is never stored."""
    for i in range(count):
        a = ord(LAST_NAME[i % len(LAST_NAME)])
        b = ord(FAVORITE_ARTIST[i % len(FAVORITE_ARTIST)])
        if i % 7 == 6:
            yield "SENSOR_FAULT"                          # corrupted sensor message
        else:
            yield str((a * (SEED_NUM + 3) + b * (i + 1)) % 140)
