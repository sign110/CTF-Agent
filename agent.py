from classifier import classify_task
from llm_client import ask_ai


class Agent:


    def __init__(self, task):

        self.task = task



    def run(self):

        print("Agent开始工作...")


        # 1. 判断题目类型

        task_type = classify_task(
            self.task.description
        )


        self.task.status = "analyzing"


        self.task.history.append(
            "任务类型:" + task_type
        )


        print("检测类型:", task_type)



        # 2. 调用AI分析

        result = ask_ai(
            self.task.description
        )


        # 3. 保存结果

        self.task.result = result


        self.task.status = "finished"


        return result