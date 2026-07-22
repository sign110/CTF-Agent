from classifier import classify_task
from llm_client import generate_plan, observe_and_decide
from tool_executor import ToolExecutor
from tools.tool_manager import list_tools


class Agent:
    def __init__(self, task):
        self.task = task
        self.executor = ToolExecutor()

    def run(self):
        return self.run_loop()

    def run_loop(self, max_iterations=2):
        print("Agent开始工作...")

        classification = None
        plan = None
        last_execution = None
        available_tools = list_tools()
        iteration = 0

        try:
            if self.task.status == "created":
                self.task.transition_to("analyzing")

            while self.task.status not in ("finished", "failed"):
                if self.task.status == "analyzing":
                    classification = classify_task(self.task.description)
                    self.task.add_history(f"任务分类: {classification['type']}")
                    self.task.add_history(f"分类置信度: {classification['confidence']}")
                    if classification["ambiguous"]:
                        self.task.add_history("分类结果存在混合类型可能")
                    self.task.transition_to("planning")

                elif self.task.status == "planning":
                    plan = generate_plan(
                        question=self.task.description,
                        classification=classification or {"type": "Unknown"},
                        available_tools=available_tools,
                    )
                    self.task.add_history("已生成攻击计划")
                    self.task.transition_to("solving")

                elif self.task.status == "solving":
                    next_step = self._pick_step(plan)
                    if not next_step or not next_step.get("tool"):
                        last_execution = {
                            "success": True,
                            "output": "当前计划步骤无需工具执行。",
                            "error": None,
                        }
                        self.task.add_history("本轮无可执行工具，进入观察")
                    else:
                        execution_request = {
                            "tool": next_step.get("tool"),
                            "args": next_step.get("args", {}),
                        }
                        last_execution = self.executor.execute(execution_request)
                        self.task.add_history(
                            f"工具执行: {execution_request['tool']} -> {last_execution['success']}"
                        )
                    self.task.transition_to("observing")

                elif self.task.status == "observing":
                    iteration += 1
                    observation = observe_and_decide(
                        question=self.task.description,
                        classification=classification or {"type": "Unknown"},
                        plan=plan or {"goal": ""},
                        last_execution=last_execution,
                        iteration=iteration,
                        max_iterations=max_iterations,
                    )
                    self.task.add_history("观察结论: " + observation["summary"])

                    if observation["finished"]:
                        result = {
                            "title": self.task.title,
                            "classification": classification,
                            "plan": plan,
                            "last_execution": last_execution,
                            "observation": observation,
                            "available_tools": available_tools,
                            "task_type": (classification or {}).get("type", "Unknown"),
                        }
                        self.task.set_result(result)
                        self.task.transition_to("finished")
                    elif observation["change_direction"]:
                        self.task.transition_to("planning")
                    else:
                        self.task.transition_to("solving")

            return self.task.result

        except Exception as exc:
            self.task.add_history(f"运行失败: {exc}")
            if self.task.status not in ("finished", "failed"):
                try:
                    self.task.transition_to("failed")
                except Exception:
                    self.task.status = "failed"
            self.task.set_result({"error": str(exc)})
            return self.task.result

    @staticmethod
    def _pick_step(plan):
        if not plan:
            return None

        for step in plan.get("steps", []):
            return step

        return None
