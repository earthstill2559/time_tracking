"""Smoke-test the running monitoring API and Celery worker without writing metrics.

Run inside the web container: python scripts/check_celery.py
"""

import json
import time
from urllib.request import Request, urlopen


def main():
    base = "http://localhost:8000/api/monitoring/summary/"
    with urlopen(Request(base + "?hours=24", data=b"", method="POST"), timeout=10) as response:
        assert response.status == 202, response.status
        queued = json.load(response)
    print("Queued:", queued["task_id"], flush=True)
    deadline = time.monotonic() + 30
    while time.monotonic() < deadline:
        with urlopen(base + queued["task_id"] + "/", timeout=10) as response:
            result = json.load(response)
        if result["status"] == "SUCCESS":
            assert isinstance(result["result"]["servers"], list)
            print("SUCCESS:", json.dumps(result["result"]))
            return
        if result["status"] == "FAILURE":
            raise RuntimeError(result["error"])
        time.sleep(1)
    raise TimeoutError("Worker did not complete the summary within 30 seconds")


if __name__ == "__main__":
    main()
