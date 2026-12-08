"""Continuously send synthetic server metrics to the TimeTrack API."""

import argparse
import json
import random
import time
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def parse_args():
    parser = argparse.ArgumentParser(
        description="Send synthetic metrics to the TimeTrack monitoring API."
    )
    parser.add_argument(
        "--url",
        default="http://localhost:8000/api/monitoring/",
        help="Monitoring API endpoint (default: %(default)s)",
    )
    parser.add_argument(
        "--server-id", type=int, default=1, help="Server ID to attach to metrics."
    )
    parser.add_argument(
        "--interval", type=float, default=5,
        help="Seconds between requests (default: %(default)s).",
    )
    parser.add_argument(
        "--count", type=int, default=0,
        help="Number of metrics to send; 0 sends until interrupted.",
    )
    return parser.parse_args()


def create_metric(server_id):
    return {
        "server_id": server_id,
        "cpu_usage": round(random.uniform(5, 95), 2),
        "ram_usage": round(random.uniform(20, 90), 2),
        "disk_usage": round(random.uniform(15, 85), 2),
        "network_in": round(random.uniform(0, 100), 2),
        "network_out": round(random.uniform(0, 100), 2),
        "created_at": datetime.now(timezone.utc).isoformat(),
    }


def send_metric(url, metric):
    body = json.dumps(metric).encode("utf-8")
    request = Request(
        url,
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(request, timeout=10) as response:
        response_body = response.read().decode("utf-8")
        return response.status, response_body


def main():
    args = parse_args()
    if args.interval <= 0:
        raise SystemExit("--interval must be greater than 0")
    if args.count < 0:
        raise SystemExit("--count must be 0 or greater")

    sent = 0
    print(f"Sending metrics to {args.url} every {args.interval:g}s (Ctrl+C to stop)")
    try:
        while args.count == 0 or sent < args.count:
            metric = create_metric(args.server_id)
            try:
                status, response_body = send_metric(args.url, metric)
                sent += 1
                print(f"[{sent}] HTTP {status}: {response_body}", flush=True)
            except HTTPError as exc:
                error_body = exc.read().decode("utf-8", errors="replace")
                print(f"HTTP {exc.code}: {error_body}", flush=True)
            except (URLError, TimeoutError) as exc:
                print(f"Request failed: {exc}", flush=True)

            if args.count == 0 or sent < args.count:
                time.sleep(args.interval)
    except KeyboardInterrupt:
        print(f"Stopped. Successfully sent {sent} metric(s).")


if __name__ == "__main__":
    main()
