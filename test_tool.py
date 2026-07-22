from tools.web_tool import get_web_content


result = get_web_content(
    "https://example.com"
)


print(result[:200])