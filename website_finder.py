from ddgs import DDGS

BLOCKED_DOMAINS = (
    "wikipedia.org",
    "linkedin.com",
    "facebook.com",
    "twitter.com",
    "instagram.com"
)

def find_official_website(organization):
    query = organization  # ❌ REMOVE "official website"

    try:
        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=10):
                url = r.get("href", "")
                if (
                    url.startswith("http")
                    and not any(b in url for b in BLOCKED_DOMAINS)
                ):
                    return url
    except:
        return None

    return None
