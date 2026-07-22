import unittest

from agent import Agent
from task import Task


class TestAgent(unittest.TestCase):
    def test_agent_run(self):
        task = Task("test", "登录页面存在sql注入")
        result = Agent(task).run()

        self.assertEqual(task.status, "finished")
        self.assertEqual(result["task_type"], "Web")
        self.assertIn("classification", result)
        self.assertIn("plan", result)
        self.assertIn("observation", result)
        self.assertIn("状态切换: analyzing", task.history)
        self.assertIn("状态切换: planning", task.history)
        self.assertIn("状态切换: solving", task.history)
        self.assertIn("状态切换: observing", task.history)
        self.assertIn("状态切换: finished", task.history)


if __name__ == "__main__":
    unittest.main()
