"""Bounded atomic publication retry; never retries scientific work."""
import os
import time


def replace_with_retry(source, destination, timeout=2.0):
    """Retry only transient Windows sharing/access conflicts for a bounded time.

    Preserve the old destination and new temporary file on permanent failure.
    This retries publishing already computed bytes, never scientific work.
    """
    deadline = time.monotonic() + timeout
    delay = .01
    while True:
        try:
            os.replace(source, destination)
            return
        except PermissionError as exc:
            if os.name != 'nt' or getattr(exc, 'winerror', None) not in (5, 32, 33):
                raise
            left = deadline - time.monotonic()
            if left <= 0:
                raise
            time.sleep(min(delay, left))
            delay = min(delay * 2, .1)
