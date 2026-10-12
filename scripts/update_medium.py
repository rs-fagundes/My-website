"""Write the 3 latest Medium articles into index.html (between the MEDIUM markers)."""
import html
import re
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

FEED = "https://medium.com/feed/@rsfagundes"
PAGE = "index.html"
START, END = "<!-- MEDIUM:START -->", "<!-- MEDIUM:END -->"
N = 3

req = urllib.request.Request(FEED, headers={"User-Agent": "Mozilla/5.0"})
root = ET.fromstring(urllib.request.urlopen(req, timeout=30).read())

rows = []
for item in root.iter("item"):
    title = html.escape(item.findtext("title", "").strip())
    link = html.escape(item.findtext("link", "").split("?")[0])
    date = parsedate_to_datetime(item.findtext("pubDate")).strftime("%b %Y")
    rows.append(
        f'        <a class="article" href="{link}" target="_blank" rel="noopener">\n'
        f'          <span class="article-title">{title}</span>\n'
        f'          <span class="article-date">{date} ↗</span>\n'
        f"        </a>"
    )
    if len(rows) == N:
        break

if not rows:
    raise SystemExit("No articles found; page left unchanged.")

page = open(PAGE, encoding="utf-8").read()
block = f"{START}\n" + "\n".join(rows) + f"\n        {END}"
new = re.sub(re.escape(START) + ".*?" + re.escape(END), lambda _: block, page, flags=re.S)
open(PAGE, "w", encoding="utf-8").write(new)
print("Updated" if new != page else "No change")
