import re
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

EMAIL_REGEX = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

GENERIC_PREFIXES = {
    "info", "contact", "support", "sales",
    "admin", "hello", "office", "enquiry",
    "marketing", "careers", "help"
}

COMMON_PATHS = [
    "",
    "/contact",
    "/about",
    "/team",
    "/staff",
    "/faculty",
    "/directory",
    "/people"
]

HEADERS = {"User-Agent": "Mozilla/5.0"}


def extract_emails_from_website(base_url):
    """
    Crawl common pages and extract emails (including mailto links)
    """
    found = set()

    for path in COMMON_PATHS:
        try:
            url = urljoin(base_url, path)
            res = requests.get(url, headers=HEADERS, timeout=6)
            soup = BeautifulSoup(res.text, "html.parser")

            # Text-based emails
            found.update(re.findall(EMAIL_REGEX, soup.get_text()))

            # mailto emails
            for a in soup.select("a[href^=mailto]"):
                email = a["href"].replace("mailto:", "").split("?")[0]
                found.add(email)

        except:
            continue

    return list({e.lower() for e in found})


def filter_generic_emails(emails):
    """
    Remove info@, contact@, etc.
    """
    cleaned = []
    for e in emails:
        local = e.split("@")[0]
        if local not in GENERIC_PREFIXES:
            cleaned.append(e)
    return cleaned


def match_email_to_person(emails, first, last):
    """
    Match real-world email patterns
    """
    first = first.lower()
    last = last.lower()

    patterns = [
        f"{first}.{last}",
        f"{first}{last}",
        f"{first[0]}{last}",
        f"{first}"
    ]

    matches = []
    for e in emails:
        local = e.split("@")[0]
        if any(p in local for p in patterns):
            matches.append(e)

    return matches


def guess_email_patterns(first, last, emails):
    """
    Infer official emails using known domain
    """
    if not emails:
        return []

    domain = emails[0].split("@")[1]
    first = first.lower()
    last = last.lower()

    return [
        f"{first}.{last}@{domain}",
        f"{first[0]}{last}@{domain}",
        f"{first}@{domain}"
    ]
