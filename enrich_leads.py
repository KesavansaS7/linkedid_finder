import pandas as pd
import time
from urllib.parse import urlparse

from linkedin_agent import find_linkedin
from website_finder import find_official_website
from email_scraper import extract_emails_from_site
from email_matcher import (
    sanitize_emails,
    filter_generic_emails,
    filter_invalid_domains,
    match_email_to_person
)

# -----------------------
# Block junk websites
# -----------------------
def is_valid_company_site(url):
    return not any(b in url for b in [
        "wikipedia.org",
        "linkedin.com",
        "facebook.com",
        "twitter.com",
        "instagram.com",
        "usnews.com"
    ])

# -----------------------
# Load CSV
# -----------------------
df = pd.read_csv("data/ccsa_leads.csv")

df["Full Name"] = df["First Name"].str.strip() + " " + df["Last Name"].str.strip()
df["Organization"] = df["Company"].fillna("").str.strip()

# Remove rows without company
df = df[df["Organization"] != ""]

output = []

# -----------------------
# Enrichment loop
# -----------------------
for _, row in df.iterrows():
    first = str(row["First Name"])
    last = str(row["Last Name"])
    name = row["Full Name"]
    org = row["Organization"]

    print(f"🔍 Enriching: {name}")

    linkedin = find_linkedin(name, org)
    website = find_official_website(org)

    matched_email = None
    emails = []

    if website and is_valid_company_site(website):
        raw = extract_emails_from_site(website)
        raw = sanitize_emails(raw)

        domain = urlparse(website).netloc.replace("www.", "")

        domain_emails = filter_invalid_domains(raw, domain)
        clean_emails = filter_generic_emails(domain_emails)

        personal = match_email_to_person(clean_emails, first, last)

        if personal:
            matched_email = personal[0]

        emails = clean_emails

    output.append({
        "Full Name": name,
        "Job Title": row.get("Job Title", ""),
        "Organization": org,
        "Website": website,
        "LinkedIn": linkedin,
        "Email": matched_email,
        "All Found Emails": ", ".join(emails)
    })

    time.sleep(2)

# -----------------------
# Save result
# -----------------------
pd.DataFrame(output).to_csv("enriched_leads_final_records.csv", index=False)
print("✅ Enrichment completed with VALID PERSON emails only")
