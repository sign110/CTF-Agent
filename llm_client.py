import re


TEMPLATES = {
    "Web": {
        "thinking": "先确认入口点与参数，再尝试识别常见 Web 漏洞利用链。",
        "next_steps": [
            "识别输入点与回显点（URL、表单、Cookie、Header）",
            "优先测试 SQL 注入、XSS、鉴权绕过",
            "记录可疑请求并构造最小复现 payload",
        ],
        "risk_points": [
            "盲目 fuzz 导致信息噪音过大",
            "忽略登录态与权限边界",
        ],
        "tool_suggestions": ["web"],
    },
    "Crypto": {
        "thinking": "先判断算法类别与编码层，再验证是否存在弱参数或可逆流程。",
        "next_steps": [
            "识别是编码、古典密码还是现代加密",
            "检查是否存在固定 IV、弱密钥、可预测随机数",
            "尝试分层还原（解码 -> 解密 -> 校验）",
        ],
        "risk_points": [
            "把编码误判为加密",
            "未先验证输入输出格式",
        ],
        "tool_suggestions": [],
    },
    "Misc": {
        "thinking": "先确定题目数据类型，再选择对应提取和分析手段。",
        "next_steps": [
            "识别附件类型（压缩包、流量、图片、二进制）",
            "提取元数据与隐藏内容",
            "把线索按时间线整理并回归验证 flag 格式",
        ],
        "risk_points": [
            "忽略文件头与编码痕迹",
            "只做单工具分析不做交叉验证",
        ],
        "tool_suggestions": [],
    },
    "Unknown": {
        "thinking": "信息不足，先补全题目信息并进行粗分类。",
        "next_steps": [
            "补充题目完整描述或附件信息",
            "抽取关键词重新分类",
            "按 Web/Crypto/Misc 三方向快速排查",
        ],
        "risk_points": ["过早进入某一方向导致偏航"],
        "tool_suggestions": [],
    },
}



def ask_ai(question, task_type="Unknown"):
    print("正在分析问题...")
    selected = TEMPLATES.get(task_type, TEMPLATES["Unknown"])

    return {
        "task_type": task_type,
        "question": question,
        "thinking": selected["thinking"],
        "next_steps": selected["next_steps"],
        "risk_points": selected["risk_points"],
        "tool_suggestions": selected["tool_suggestions"],
    }



def _extract_first_url(text):
    if not text:
        return None

    match = re.search(r"https?://[^\s]+", text)
    return match.group(0) if match else None



def generate_plan(question, classification, available_tools):
    task_type = classification.get("type", "Unknown")
    base = ask_ai(question, task_type=task_type if task_type != "Mixed" else "Unknown")

    steps = []
    step_id = 1
    for action in base["next_steps"]:
        tool_name = None
        tool_args = {}

        if "web" in base["tool_suggestions"] and "web" in available_tools:
            url = _extract_first_url(question)
            if url:
                tool_name = "web"
                tool_args = {"url": url}

        steps.append(
            {
                "step": step_id,
                "action": action,
                "tool": tool_name,
                "args": tool_args,
                "reason": base["thinking"],
            }
        )
        step_id += 1

    return {
        "goal": f"完成 {task_type} 方向的初步解题分析",
        "steps": steps,
        "risk_points": base["risk_points"],
    }



def observe_and_decide(question, classification, plan, last_execution, iteration, max_iterations=2):
    if last_execution and not last_execution.get("success"):
        return {
            "continue": iteration < max_iterations,
            "finished": False,
            "change_direction": True,
            "summary": f"工具执行失败，建议回到规划阶段: {last_execution.get('error')}",
        }

    if iteration >= max_iterations or not last_execution:
        return {
            "continue": False,
            "finished": True,
            "change_direction": False,
            "summary": "达到当前迭代上限，输出当前分析结果。",
        }

    output_preview = str(last_execution.get("output", ""))[:200]
    return {
        "continue": False,
        "finished": True,
        "change_direction": False,
        "summary": f"已获取工具结果，当前可结束初步分析: {output_preview}",
    }
