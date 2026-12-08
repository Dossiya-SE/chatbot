"""Offline tests of completed-turn history and failed-stream isolation."""

import runpy
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

APP = Path(__file__).resolve().parents[1] / "streamlit_app.py"


class FakeAPIError(Exception):
    pass


class TurnTests(unittest.TestCase):
    def execute(self, *, failure=None, response="answer"):
        original = [
            {"role": "user", "content": "previous question"},
            {"role": "assistant", "content": "previous answer"},
        ]
        # Support both Streamlit membership and attribute access.
        class SessionState(SimpleNamespace):
            def __contains__(self, key):
                return hasattr(self, key)

        state = SessionState(messages=list(original))
        st = MagicMock()
        st.session_state = state
        st.text_input.return_value = "mock-credential-not-real"
        st.chat_input.return_value = "new question"
        st.write_stream.return_value = response
        client = MagicMock()
        if failure == "request":
            client.chat.completions.create.side_effect = FakeAPIError()
        if failure == "stream":
            st.write_stream.side_effect = FakeAPIError()
        api = SimpleNamespace(OpenAI=MagicMock(return_value=client), OpenAIError=FakeAPIError)
        with patch.dict(sys.modules, {"streamlit": st, "openai": api}):
            runpy.run_path(str(APP))
        sent = client.chat.completions.create.call_args.kwargs["messages"]
        self.assertEqual(sent, original + [{"role": "user", "content": "new question"}])
        return st, state.messages, original

    def test_success_saves_complete_turn(self):
        st, saved, original = self.execute()
        self.assertEqual(saved, original + [
            {"role": "user", "content": "new question"},
            {"role": "assistant", "content": "answer"},
        ])
        st.error.assert_not_called()

    def test_request_failure_preserves_history(self):
        st, saved, original = self.execute(failure="request")
        self.assertEqual(saved, original)
        st.error.assert_called_once()

    def test_stream_failure_preserves_history(self):
        st, saved, original = self.execute(failure="stream")
        self.assertEqual(saved, original)
        st.error.assert_called_once()

    def test_empty_response_preserves_history(self):
        st, saved, original = self.execute(response=" ")
        self.assertEqual(saved, original)
        st.error.assert_called_once()


if __name__ == "__main__":
    unittest.main()
