# Regex Data Extraction & Secure Validation

## Overview
This project extracts structured data from messy real-world text using regex.  
It demonstrates accuracy, robustness, and security awareness.

## Features
- Extracts:
  - Emails
  - URLs
  - Phone numbers
  - Credit card numbers (masked)
  - Hashtags
  - Currency amounts
  - Time (12h/24h)
  - HTML tags
- Rejects unsafe/malformed input (e.g., `<script>` injection)
- Outputs structured JSON

## Security Considerations
- **Credit cards** are masked to avoid exposing sensitive data.
- **Malformed inputs** (e.g., `user@@example..com`, `http:/bad-url`) are ignored.
- **Injection attempts** (e.g., `<script>`) are flagged as rejected.

## Usage
1. Clone the repo:
   ```bash
   git clone https://github.com/alu_regex-data-extraction-{YourUsername}.git

