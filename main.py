import re
import json

# ==============================
# Regex Data Extraction Program
# ==============================
# This program extracts structured data (emails, URLs, phone numbers, credit cards, etc.)
# from messy real-world text using regex. It also demonstrates security awareness
# by rejecting malformed input and masking sensitive data.

# Step 1: Read input from file
with open("sample_input.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()

# Step 2: Define regex patterns
patterns = {
    "emails": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    "urls": r"https?:\/\/(?:www\.)?[A-Za-z0-9.-]+(?:\.[A-Za-z]{2,})(?:\/[^\s]*)?",
    "phones": r"(?:\+?\d{1,3}[\s.-]?)?(?:\(\d{3}\)|\d{3})[\s.-]?\d{3}[\s.-]?\d{4}",
    "credit_cards": r"\b(?:\d{4}[- ]?){3}\d{4}\b",
    "hashtags": r"#\w+",
    "currency": r"\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?",
    "time": r"\b(?:[01]?\d|2[0-3]):[0-5]\d(?:\s?[APMapm]{2})?\b",
    "html_tags": r"<[^>]+>"
}

# Step 3: Extract matches
results = {}
for key, pattern in patterns.items():
    matches = re.findall(pattern, raw_text)
    results[key] = matches

# Step 4: Security handling
# Mask credit card numbers (show only last 4 digits)
def mask_credit_cards(cards):
    masked = []
    for card in cards:
        masked.append(re.sub(r"\d{12}(\d{4})", r"**** **** **** \1", card))
    return masked

if "credit_cards" in results:
    results["credit_cards"] = mask_credit_cards(results["credit_cards"])

# Reject unsafe/malformed inputs (basic examples)
unsafe_inputs = []
for item in re.findall(patterns["html_tags"], raw_text):
    if "script" in item.lower():
        unsafe_inputs.append(item)

results["rejected"] = unsafe_inputs

# Step 5: Output structured JSON
print("=== Final Structured Output ===")
print(json.dumps(results, indent=4))

