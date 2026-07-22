from tools.tool_manager import use_tool


result = use_tool(
    "web",
    "https://example.com"
)

print(result[:200])