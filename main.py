from task import Task
from agent import Agent

title=input("请输入题目标题：")

description = input("请输入你的问题：")

task=Task(
    title,
    description
)

agent=Agent(task)

result=agent.run()

print("\n=====结果=====")

print(result)

print("\n=====任务状态=====")

print(task.status)

print("\n=====任务历史=====")

print(task.history)