import re

GENERIC_PREFIXES = {
    "info", "contact", "support", "sales",
    "admin", "hello", "office", "enquiry",
    "marketing", "careers", "help", "hr"
}

BLOCKED_DOMAINS = (
    "freshservice.com",
    "zendesk.com",
    "helpscout.net",
    "servicenow.com",
    "jira.com"
)

EMAIL_REGEX = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"


def sanitize_emails(emails):
    """
    Remove broken / malformed emails
    """
    clean = []
    for e in emails:
        e = e.strip().lower()
        if " " in e:
            continue
        if not re.match(EMAIL_REGEX, e):
            continue
        clean.append(e)
    return clean


def filter_generic_emails(emails):
    """
    Remove info@, hr@, support@ etc.
    """
    filtered = []
    for e in emails:
        local = e.split("@")[0]
        if local not in GENERIC_PREFIXES:
            filtered.append(e)
    return filtered


def filter_invalid_domains(emails, company_domain):
    """
    Keep only real company domain emails
    """
    valid = []
    for e in emails:
        domain = e.split("@")[-1]
        if domain == company_domain and not any(b in domain for b in BLOCKED_DOMAINS):
            valid.append(e)
    return valid


def match_email_to_person(emails, first, last):
    """
    STRICT matching — no guessing
    """
    first = first.lower()
    last = last.lower()

    patterns = {
        f"{first}.{last}",
        f"{first}{last}",
        f"{first[0]}{last}"
    }

    matches = []
    for e in emails:
        local = e.split("@")[0]
        if local in patterns:
            matches.append(e)

    return matches
