from tools.web_tool import get_web_content


# 工具列表
tools = {

    "web": get_web_content

}



# 调用工具函数
def use_tool(tool_name, *args):

    if tool_name in tools:

        tool = tools[tool_name]

        result = tool(*args)

        return result


    else:

        return "不存在该工具"