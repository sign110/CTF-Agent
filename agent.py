from classifier import classify_task
from llm_client import ask_ai
from tools.tool_manager import list_tools


class Agent:
    def __init__(self, task):
        self.task = task

    def run(self):
        print("Agent开始工作...")

        try:
            self.task.transition_to("analyzing")
            task_type = classify_task(self.task.description)
            self.task.add_history("任务类型: " + task_type)
            print("检测类型:", task_type)

            self.task.transition_to("planning")
            reasoning = ask_ai(self.task.description, task_type=task_type)
            self.task.add_history("已生成解题步骤")

            self.task.transition_to("solving")
            reasoning["available_tools"] = list_tools()
            self.task.add_history("已附加可用工具信息")

            result = {
                "title": self.task.title,
                "task_type": task_type,
                "analysis": reasoning,
            }

            self.task.set_result(result)
            self.task.transition_to("finished")
            return result

        except Exception as exc:
            self.task.add_history(f"运行失败: {exc}")
            if self.task.status not in ("finished", "failed"):
                try:
                    self.task.transition_to("failed")
                except Exception:
                    self.task.status = "failed"
            self.task.set_result({"error": str(exc)})
            return self.task.result
