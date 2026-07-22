import unittest
from unittest.mock import patch

from tool_executor import ToolExecutor


class TestToolExecutor(unittest.TestCase):
    @patch("tool_executor.use_tool")
    def test_execute_success(self, mock_use_tool):
        mock_use_tool.return_value = {"ok": True, "content": "abc"}
        result = ToolExecutor().execute({"tool": "web", "args": {"url": "https://a.com"}})
        self.assertTrue(result["success"])
        self.assertEqual(result["output"], "abc")

    @patch("tool_executor.use_tool")
    def test_execute_failure(self, mock_use_tool):
        mock_use_tool.return_value = {"ok": False, "error": "boom"}
        result = ToolExecutor().execute({"tool": "web", "args": {"url": "https://a.com"}})
        self.assertFalse(result["success"])
        self.assertEqual(result["error"], "boom")


if __name__ == "__main__":
    unittest.main()
