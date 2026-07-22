def classify_task(description):
    description=description.lower()
    web_keywords = [
        "login",
        "http",
        "website",
        "sql",
        "xss",
        "cookie",
        "网页",
        "登录"
    ]


    # Crypto题关键词
    crypto_keywords = [
        "rsa",
        "aes",
        "encrypt",
        "cipher",
        "密码",
        "加密"
    ]


    # Misc题关键词
    misc_keywords = [
        "file",
        "zip",
        "pcap",
        "文件",
        "流量"
    ]


    for word in web_keywords:
        if word in description:
            return "Web"


    for word in crypto_keywords:
        if word in description:
            return "Crypto"


    for word in misc_keywords:
        if word in description:
            return "Misc"


    return "Unknown"