import re
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

EMAIL_REGEX = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

COMMON_PATHS = [
    "",
    "/contact",
    "/about",
    "/team",
    "/staff",
    "/directory",
    "/people"
]

HEADERS = {"User-Agent": "Mozilla/5.0"}


def extract_emails_from_site(base_url):
    found = set()

    for path in COMMON_PATHS:
        try:
            url = urljoin(base_url, path)
            r = requests.get(url, headers=HEADERS, timeout=6)
            soup = BeautifulSoup(r.text, "html.parser")

            # text emails
            found.update(re.findall(EMAIL_REGEX, soup.get_text()))

            # mailto emails
            for a in soup.select("a[href^=mailto]"):
                email = a["href"].replace("mailto:", "").split("?")[0]
                found.add(email)

        except:
            continue

    return list(found)
