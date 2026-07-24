import re
from typing import List, Dict
records = [
    "Name: Alice Johnson | Email: alice.j@gmail.com | Phone: (555) 123-4567 | Joined: 01/15/2023",
    "Name: Bob Smith | Email: bob_smith@yahoo.com | Phone: 555.987.6543 | Joined: 03-22-2023",
    "Name: Charlie Brown | Email: charlie@outlook.com | Phone: 555 111 2222 | Joined: 2023/07/01",
    "Name: Diana Prince | Email: diana.prince@company.co.uk | Phone: (555)444-3333 | Joined: 11/30/2023",
]

NAME_RE = re.compile(r"Name:\s*([^|]+?)\s*(?=\||\Z)")
EMAIL_RE = re.compile(r"Email:\s*([^|\s]+@[^|\s]+)")
# Phone formats: (555) 123-4567, (555)444-3333, 555.987.6543, 555 111 2222, 555-111-2222
PHONE_RE = re.compile(
    r"Phone:\s*(?:\(\s*(\d{3})\s*\)\s*|(\d{3})[\.\-\s])\s*(\d{3})[\.\-\s]?(\d{4})"
)
# Date formats: MM/DD/YYYY, MM-DD-YYYY, YYYY/MM/DD (basic coverage for given examples)
DATE_RE = re.compile(
    r"Joined:\s*(\d{2}[/-]\d{2}[/-]\d{4}|\d{4}/\d{2}/\d{2})"
)
def extract_names(rows: List[str]) -> List[str]:
    names = []
    for line in rows:
        m = NAME_RE.search(line)
        if m:
            names.append(m.group(1).strip())
    return names
def extract_emails(rows: List[str]) -> List[str]:
    emails = []
    for line in rows:
        m = EMAIL_RE.search(line)
        if m:
            emails.append(m.group(1).strip())
    return emails
def normalize_phones(rows: List[str]) -> List[str]:
    """
    Return phones normalized to XXX-XXX-XXXX.
    Handles:
      - (555) 123-4567
      - (555)444-3333
      - 555.987.6543
      - 555 111 2222
      - 555-111-2222
    """
    normalized = []
    for line in rows:
        m = PHONE_RE.search(line)
        if m:
            # Groups: (1) area if in parens, (2) area if plain, (3) prefix, (4) line
            area = m.group(1) or m.group(2)
            prefix = m.group(3)
            last4 = m.group(4)
            normalized.append(f"{area}-{prefix}-{last4}")
    return normalized
def extract_dates(rows: List[str]) -> List[str]:
    dates = []
    for line in rows:
        m = DATE_RE.search(line)
        if m:
            dates.append(m.group(1))
    return dates
def parse_record(line: str) -> Dict[str, str]:
    """Bonus: Parse a single record to a dict with normalized phone."""
    name = NAME_RE.search(line)
    email = EMAIL_RE.search(line)
    phone = PHONE_RE.search(line)
    date = DATE_RE.search(line)
    # Normalize phone if present
    phone_norm = None
    if phone:
        area = phone.group(1) or phone.group(2)
        prefix = phone.group(3)
        last4 = phone.group(4)
        phone_norm = f"{area}-{prefix}-{last4}"
    return {
        "name": name.group(1).strip() if name else "",
        "email": email.group(1).strip() if email else "",
        "phone": phone_norm or "",
        "joined": date.group(1) if date else "",
    }
def parse_records(rows: List[str]) -> List[Dict[str, str]]:
    return [parse_record(line) for line in rows]
# -------------------------
# Test output
# -------------------------
if __name__ == "__main__":
    print("Names:", extract_names(records))
    print("Emails:", extract_emails(records))
    print("Phones (normalized):", normalize_phones(records))
    print("Dates:", extract_dates(records))
    print("Parsed:")
    for d in parse_records(records):
        print(d)