TASK_RULES = {
    "Web": [
        ("login", 3),
        ("http", 2),
        ("https", 2),
        ("website", 2),
        ("sql", 3),
        ("sqli", 3),
        ("xss", 3),
        ("cookie", 2),
        ("csrf", 2),
        ("网页", 2),
        ("登录", 3),
        ("注入", 2),
    ],
    "Crypto": [
        ("rsa", 3),
        ("aes", 3),
        ("encrypt", 2),
        ("decrypt", 2),
        ("cipher", 2),
        ("hash", 2),
        ("base64", 1),
        ("密码", 2),
        ("加密", 3),
        ("解密", 3),
    ],
    "Misc": [
        ("file", 2),
        ("zip", 2),
        ("pcap", 3),
        ("forensics", 3),
        ("stego", 2),
        ("binwalk", 2),
        ("文件", 2),
        ("流量", 3),
        ("隐写", 3),
    ],
}



def score_task_types(description):
    text = (description or "").lower()
    scores = {task_type: 0 for task_type in TASK_RULES}
    hits = {task_type: [] for task_type in TASK_RULES}

    for task_type, rules in TASK_RULES.items():
        for keyword, weight in rules:
            if keyword in text:
                scores[task_type] += weight
                hits[task_type].append(keyword)

    return scores, hits



def classify_task(description):
    scores, _ = score_task_types(description)

    top_score = max(scores.values())
    if top_score == 0:
        return "Unknown"

    winners = [name for name, score in scores.items() if score == top_score]
    if len(winners) > 1:
        return "Unknown"

    return winners[0]
