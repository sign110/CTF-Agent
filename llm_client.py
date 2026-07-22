def ask_ai(question, task_type="Unknown"):
    print("正在分析问题...")

    templates = {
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

    selected = templates.get(task_type, templates["Unknown"])

    return {
        "task_type": task_type,
        "question": question,
        "thinking": selected["thinking"],
        "next_steps": selected["next_steps"],
        "risk_points": selected["risk_points"],
        "tool_suggestions": selected["tool_suggestions"],
    }
