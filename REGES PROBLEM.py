# -*- coding: utf-8 -*-
"""
Regex Problems 1-5
"""
import re

# ==========================================
# Problem 1: Extract Email Addresses
# ==========================================
text  = "Contact us at support@example.com or sales@company.net."
text2 = "Heat @ 200 C for 3 minutes"
text3 = "We we purchaes 200 units@ $40 each, let me know at if that works, I'm SmithW@dubious.com"

email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'

print("--- Problem 1: Emails ---")
for t in [text, text2, text3]:
    emails = re.findall(email_pattern, t)
    print(f"Found: {emails}")

# ==========================================
# Problem 2: Extract Dates (Month/Day/Year)
# ==========================================
text  = "The event will be held on 10-27-2023."
text2 = "Today is 7/24/2025"
text3 = "The part number is 123-1-3785"

date_pattern = r'\b\d{1,2}[/-]\d{1,2}[/-]\d{4}\b'

print("\n--- Problem 2: Dates ---")
for t in [text, text2, text3]:
    dates = re.findall(date_pattern, t)
    print(f"Found: {dates}")

# ==========================================
# Problem 3: Starts with 'A' or 'a'
# ==========================================
text  = "Bob is out sick today"
text2 = "again, Bob is out sick"
text3 = "Aargh, we will be short-handed for the dinner rush"

start_a_pattern = r'^[Aa].*'

print("\n--- Problem 3: Starts with A ---")
for t in [text, text2, text3]:
    match = re.findall(start_a_pattern, t)
    print(f"Match: {match}")

# ==========================================
# Problem 4: Remove Excess Spaces
# ==========================================
text  = "    Hello    Delaware  !!"
text2 = "Were is  Bob?"
text3 = " How  did we get      here"

space_pattern = r'\s+'

print("\n--- Problem 4: Clean Spaces ---")
for t in [text, text2, text3]:
    cleaned = re.sub(space_pattern, ' ', t).strip()
    print(f"Cleaned: '{cleaned}'")

# ==========================================
# Problem 5: Extract Full Web Address
# ==========================================
text  = "check out the website at https://WiggleWare.com"
text2 = "The reference site is http://lotsa_bugs.edu"

web_pattern = r'https?://[^\s]+'

print("\n--- Problem 5: Web Addresses ---")
for t in [text, text2]:
    urls = re.findall(web_pattern, t)
    print(f"URL: {urls}")