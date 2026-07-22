import unittest

from tools.tool_manager import use_tool


class TestToolManager(unittest.TestCase):
    def test_unknown_tool(self):
        result = use_tool("not_exists")
        self.assertFalse(result["ok"])
        self.assertIn("不存在该工具", result["error"])


if __name__ == "__main__":
    unittest.main()
