"""Stand-in test runner: calls every test_* function in test_app.py."""
import sys
import time
import traceback

import test_app

start, failed = time.time(), 0
names = [n for n in dir(test_app) if n.startswith("test_")]
for n in names:
    try:
        getattr(test_app, n)()
        print(f"test_app.py::{n} PASSED")
    except AssertionError:
        failed += 1
        line = traceback.extract_tb(sys.exc_info()[2])[-1].line
        print(f"test_app.py::{n} FAILED\n    {line}")
print(f"== {len(names)-failed} passed, {failed} failed in {time.time()-start:.2f}s ==")
sys.exit(1 if failed else 0)
