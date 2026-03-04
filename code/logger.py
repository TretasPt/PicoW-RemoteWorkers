import _thread
import time

# This lock is shared across both cores
print_lock = _thread.allocate_lock()

def safe_print(*args, **kwargs):
    # Acquire the lock (wait if someone else is printing)
    with print_lock:
        print(*args, **kwargs)