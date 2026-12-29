"""Live web search for current entertainment and fandom information."""

from ddgs import DDGS


def search_web(query: str, max_results: int = 6) -> list[dict[str, str]]:
    """Search the public web and return a small, normalized set of results."""
    query = " ".join(query.split())[:500]
    if not query:
        return []
    try:
        raw_results = DDGS().text(
            query,
            region="wt-wt",
            safesearch="moderate",
            max_results=max_results,
        )
        results = []
        for item in raw_results or []:
            title = str(item.get("title", "")).strip()
            url = str(item.get("href", "")).strip()
            snippet = str(item.get("body", "")).strip()
            if title and url.startswith(("https://", "http://")):
                results.append({"title": title[:300], "url": url[:1000], "snippet": snippet[:1200]})
        return results
    except Exception:
        # Search is an optional live capability; chat should still work if it is unavailable.
        return []
