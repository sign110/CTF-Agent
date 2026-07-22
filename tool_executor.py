from tools.tool_manager import use_tool


class ToolExecutor:
    def execute(self, request):
        tool_name = (request or {}).get("tool")
        args = (request or {}).get("args", {})

        if not tool_name:
            return {
                "success": False,
                "output": None,
                "error": "缺少工具名称",
            }

        if not isinstance(args, dict):
            return {
                "success": False,
                "output": None,
                "error": "工具参数必须是字典",
            }

        try:
            raw_result = use_tool(tool_name, **args)
        except Exception as exc:
            return {
                "success": False,
                "output": None,
                "error": str(exc),
            }

        if isinstance(raw_result, dict) and "ok" in raw_result:
            if raw_result["ok"]:
                output = raw_result.get("content", raw_result)
                return {"success": True, "output": output, "error": None}
            return {
                "success": False,
                "output": raw_result.get("content"),
                "error": raw_result.get("error", "工具执行失败"),
            }

        return {
            "success": True,
            "output": raw_result,
            "error": None,
        }
