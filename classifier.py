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
        ("injection", 2),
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
        ("traffic", 2),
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



def classify_task(description, ambiguity_gap=2):
    scores, hits = score_task_types(description)
    ranked = sorted(scores.items(), key=lambda item: item[1], reverse=True)

    top_type, top_score = ranked[0]
    second_score = ranked[1][1] if len(ranked) > 1 else 0
    total_score = sum(scores.values())

    if top_score == 0:
        return {
            "type": "Unknown",
            "confidence": 0.0,
            "ambiguous": False,
            "scores": scores,
            "hits": {k: v for k, v in hits.items() if v},
            "candidates": [],
        }

    confidence = round(top_score / total_score, 4) if total_score else 0.0
    ambiguous = second_score > 0 and (top_score - second_score) <= ambiguity_gap

    tied_candidates = [name for name, score in ranked if score == top_score and score > 0]
    if len(tied_candidates) > 1:
        top_type = "Mixed"
        ambiguous = True

    candidates = [name for name, score in ranked if score > 0 and (top_score - score) <= ambiguity_gap]

    return {
        "type": top_type,
        "confidence": confidence,
        "ambiguous": ambiguous,
        "scores": scores,
        "hits": {k: v for k, v in hits.items() if v},
        "candidates": candidates,
    }
