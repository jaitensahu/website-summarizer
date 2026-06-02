from calendar import c
from bs4.element import Tag


import requests
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
}

def scrap_website(url):
    try:
        response = requests.get(url, headers=headers)
        clean_response = BeautifulSoup(response.text, "html.parser")
        title = clean_response.title.string if clean_response.title else "No title"
        body = clean_response.body

        if body:
            for irrelevant in body(
                ["script", "style", "header", "footer", "nav", "aside"]
            ):
                irrelevant.decompose()
            content = body.get_text(separator="\n", strip=True)
        else:
            content = "No body content found."

        return {
            "title": title,
            "content": content,
        }
    except Exception as e:
        return {
            "title": "Error Fetching Site",
            "content": f"Could not load page. Technical details: {str(e)}",
        }
