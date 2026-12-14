import webbrowser
from urllib.parse import quote_plus, urlparse


def open_website(url: str) -> str:
    """Open a website in the default browser.

    Args:
        url: Web address, for example youtube.com
    """
    if "://" not in url:
        url = "https://" + url
    parts = urlparse(url)
    if parts.scheme not in ("http", "https") or "." not in parts.netloc:
        return "That is not a valid web address."
    webbrowser.open(url)
    return f"Opened {parts.netloc}."


def search_web(query: str) -> str:
    """Search the web.

    Args:
        query: What to search for
    """
    webbrowser.open("https://www.google.com/search?q=" + quote_plus(query))
    return f"Searched for {query}."
