from datetime import timedelta
from unittest.mock import patch
from uuid import uuid4

from django.test import SimpleTestCase, TestCase
from django.utils import timezone
from kombu.exceptions import OperationalError
from ninja.testing import TestClient

from .api import router
from .models import ServerMetric
from .tasks import summarize_metrics


class SummaryTaskTests(TestCase):
    databases = {"default", "timescale"}

    def test_summary_filters_window_and_server(self):
        end = timezone.now()
        start = end - timedelta(hours=1)
        for server_id, cpu, timestamp in [
            (1, 20, start), (1, 40, start + timedelta(minutes=30)),
            (1, 100, end), (1, 100, start - timedelta(seconds=1)),
            (2, 90, start),
        ]:
            ServerMetric.objects.create(
                server_id=server_id, cpu_usage=cpu, ram_usage=50,
                disk_usage=60, created_at=timestamp,
            )
        result = summarize_metrics.run(start.isoformat(), end.isoformat(), 1)
        self.assertEqual(result["servers"], [{
            "server_id": 1, "sample_count": 2, "avg_cpu": 30,
            "avg_ram": 50, "avg_disk": 60,
        }])
        self.assertEqual(
            summarize_metrics.run(start.isoformat(), end.isoformat(), 99)["servers"],
            [],
        )


class SummaryAPITests(SimpleTestCase):
    def setUp(self):
        self.client = TestClient(router)

    @patch("app.monitoring.api.summarize_metrics.apply_async")
    def test_queue_and_validate_window(self, enqueue):
        enqueue.return_value.id = str(uuid4())
        response = self.client.post("/summary/?hours=2&server_id=7")
        self.assertEqual(response.status_code, 202)
        self.assertEqual(response.json()["task_id"], enqueue.return_value.id)
        self.assertEqual(enqueue.call_args.kwargs["args"][2], 7)
        enqueue.reset_mock()
        self.assertEqual(self.client.post("/summary/?hours=0").status_code, 422)
        enqueue.assert_not_called()

    @patch("app.monitoring.api.summarize_metrics.apply_async", side_effect=OperationalError)
    def test_broker_unavailable(self, enqueue):
        self.assertEqual(self.client.post("/summary/").status_code, 503)

    @patch("app.monitoring.api.AsyncResult")
    def test_status_result_and_safe_failure(self, result):
        result.return_value.state = "SUCCESS"
        result.return_value.result = {"servers": []}
        response = self.client.get(f"/summary/{uuid4()}/")
        self.assertEqual(response.json()["result"], {"servers": []})
        result.return_value.state = "FAILURE"
        result.return_value.result = RuntimeError("private connection details")
        response = self.client.get(f"/summary/{uuid4()}/")
        self.assertNotIn("private", response.content.decode())
