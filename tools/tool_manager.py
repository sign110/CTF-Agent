from tools.web_tool import get_web_content


tools = {
    "web": get_web_content,
}



def register_tool(tool_name, tool_func):
    tools[tool_name] = tool_func



def list_tools():
    return list(tools.keys())



def use_tool(tool_name, *args, **kwargs):
    if tool_name not in tools:
        return {"ok": False, "error": "不存在该工具"}

    tool = tools[tool_name]
    return tool(*args, **kwargs)
