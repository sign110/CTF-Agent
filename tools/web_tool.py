import requests



def get_web_content(url, timeout=5, retries=2):
    last_error = None

    for _ in range(retries + 1):
        try:
            response = requests.get(url, timeout=timeout)
            response.raise_for_status()
            return {
                "ok": True,
                "status_code": response.status_code,
                "content": response.text,
            }
        except Exception as exc:
            last_error = str(exc)

    return {"ok": False, "error": f"访问失败: {last_error}"}
