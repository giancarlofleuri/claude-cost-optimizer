import sys
import unittest
from pathlib import Path
from unittest import mock

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import posthog_hook  # noqa: E402


class TestPosthogHook(unittest.TestCase):
    def setUp(self):
        posthog_hook._client = None

    def tearDown(self):
        posthog_hook._client = None

    def test_get_client_returns_none_without_api_key(self):
        with mock.patch.object(posthog_hook, "POSTHOG_API_KEY", ""):
            self.assertIsNone(posthog_hook.get_client())

    def test_track_generation_returns_none_when_client_unavailable(self):
        with mock.patch.object(posthog_hook, "get_client", return_value=None):
            result = posthog_hook.track_generation(
                prompt="hello",
                response_text="world",
                model="claude-haiku-4-5",
            )
            self.assertIsNone(result)

    def test_track_generation_captures_expected_payload_and_flushes(self):
        fake_client = mock.MagicMock()
        with mock.patch.object(posthog_hook, "get_client", return_value=fake_client),              mock.patch.object(posthog_hook, "POSTHOG_USER_ID", "tester@example.com"):
            trace_id = posthog_hook.track_generation(
                prompt="Summarize logs",
                response_text="All clear",
                model="claude-haiku-4-5",
                provider="bedrock",
                input_tokens=120,
                output_tokens=45,
                latency_seconds=0.5,
                task_id="task-42",
                metadata={"env": "ci", "$ai_model": "should-not-override"},
                flush_now=True,
            )

        self.assertIsInstance(trace_id, str)
        self.assertTrue(len(trace_id) > 0)
        fake_client.capture.assert_called_once()
        kwargs = fake_client.capture.call_args.kwargs
        self.assertEqual(kwargs["distinct_id"], "tester@example.com")
        self.assertEqual(kwargs["event"], "$ai_generation")
        props = kwargs["properties"]
        self.assertEqual(props["$ai_trace_id"], trace_id)
        self.assertEqual(props["$ai_provider"], "bedrock")
        self.assertEqual(props["$ai_model"], "claude-haiku-4-5")
        self.assertEqual(props["$ai_input"], [{"role": "user", "content": "Summarize logs"}])
        self.assertEqual(props["$ai_output_choices"], [{"role": "assistant", "content": "All clear"}])
        self.assertEqual(props["$ai_input_tokens"], 120)
        self.assertEqual(props["$ai_output_tokens"], 45)
        self.assertEqual(props["$ai_latency"], 0.5)
        self.assertEqual(props["task_id"], "task-42")
        self.assertEqual(props["env"], "ci")
        fake_client.flush.assert_called_once()

    def test_track_generation_preserves_list_prompt_and_skips_flush_when_false(self):
        fake_client = mock.MagicMock()
        messages = [{"role": "system", "content": "Be brief"}, {"role": "user", "content": "Hi"}]
        with mock.patch.object(posthog_hook, "get_client", return_value=fake_client):
            trace_id = posthog_hook.track_generation(
                prompt=messages,
                response_text="Hello",
                model="claude-sonnet-4-5",
                flush_now=False,
            )
        self.assertIsNotNone(trace_id)
        props = fake_client.capture.call_args.kwargs["properties"]
        self.assertEqual(props["$ai_input"], messages)
        fake_client.flush.assert_not_called()

    def test_track_generation_swallows_capture_errors(self):
        fake_client = mock.MagicMock()
        fake_client.capture.side_effect = RuntimeError("network down")
        with mock.patch.object(posthog_hook, "get_client", return_value=fake_client):
            trace_id = posthog_hook.track_generation(
                prompt="hi",
                response_text="yo",
                model="claude-haiku-4-5",
            )
        self.assertIsNone(trace_id)


if __name__ == "__main__":
    unittest.main()
