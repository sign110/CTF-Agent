import json

from agent import Agent
from task import Task


def main():
    title = input("请输入题目标题：")
    description = input("请输入你的问题：")

    task = Task(title, description)
    agent = Agent(task)

    result = agent.run()

    print("\n=====结果=====")
    print(json.dumps(result, ensure_ascii=False, indent=2))

    print("\n=====任务状态=====")
    print(task.status)

    print("\n=====任务历史=====")
    print(json.dumps(task.history, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
