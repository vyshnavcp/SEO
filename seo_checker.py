import requests
from bs4 import BeautifulSoup

URL = "http://127.0.0.1:8000/"

response = requests.get(URL)

print("\nSTATUS:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

# TITLE
title = soup.title

if title:
    print("\nTITLE:", title.text)
else:
    print("\n❌ No title found")

# META DESCRIPTION
meta = soup.find("meta", attrs={"name": "description"})

if meta:
    print("\nMETA DESCRIPTION:")
    print(meta.get("content"))
else:
    print("\n❌ No meta description")

# H1 TAGS
h1_tags = soup.find_all("h1")

print(f"\nH1 TAGS: {len(h1_tags)}")

for h1 in h1_tags:
    print("-", h1.text.strip())

# IMAGES
images = soup.find_all("img")

missing_alt = 0

for img in images:
    if not img.get("alt"):
        missing_alt += 1

print(f"\nTOTAL IMAGES: {len(images)}")
print(f"IMAGES WITHOUT ALT: {missing_alt}")

# LINKS
links = soup.find_all("a")

print(f"\nTOTAL LINKS: {len(links)}")