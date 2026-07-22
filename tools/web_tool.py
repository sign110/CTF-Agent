import requests

def get_web_content(url):
    
    try:

        response = requests.get(
            url,
            timeout=5
        )

        return response.text
    
    except Exception as e:

        return "访问失败:" + str(e)