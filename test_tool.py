import unittest
from unittest.mock import Mock, patch

from tools.web_tool import get_web_content


class TestWebTool(unittest.TestCase):
    @patch("tools.web_tool.requests.get")
    def test_get_web_content_success(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = "hello"
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = get_web_content("https://example.com")
        self.assertTrue(result["ok"])
        self.assertEqual(result["content"], "hello")

    @patch("tools.web_tool.requests.get")
    def test_get_web_content_failure(self, mock_get):
        mock_get.side_effect = Exception("network error")

        result = get_web_content("https://example.com", retries=1)
        self.assertFalse(result["ok"])
        self.assertIn("访问失败", result["error"])


if __name__ == "__main__":
    unittest.main()
