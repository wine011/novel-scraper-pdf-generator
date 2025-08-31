

import requests
from bs4 import BeautifulSoup
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from url_utils import get_chapter_urls
from concurrent.futures import ThreadPoolExecutor, as_completed

# Get chapter URLs automatically from the table of contents
toc_url = "<website_url_here>"
chapter_urls = get_chapter_urls(toc_url)

styles = getSampleStyleSheet()
doc = SimpleDocTemplate("novel.pdf")
story = []


headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
}

import time
def fetch_chapter(idx_url_tuple, max_retries=3, delay=5):
    idx, url = idx_url_tuple
    print(f"Fetching {url} ...")
    for attempt in range(1, max_retries + 1):
        try:
            r = requests.get(url, headers=headers, timeout=30)
            soup = BeautifulSoup(r.text, "html.parser")
            chapter_title_tag = soup.find("h1")
            chapter_content = soup.find("div", {"id": "htmlContent"})
            if not chapter_title_tag or not chapter_content:
                print(f"❌ Could not find chapter content or title for {url}. Skipping.")
                url_id = url.rstrip('/').split('/')[-1]
                html_filename = f"failed_{url_id}.html"
                with open(html_filename, "w", encoding="utf-8") as f:
                    f.write(r.text)
                print(f"Saved HTML to {html_filename}")
                return (idx, None)
            chapter_title = chapter_title_tag.get_text(strip=True)
            chapter_text = chapter_content.get_text(separator="\n", strip=True)
            return (idx, (chapter_title, chapter_text))
        except Exception as e:
            print(f"Error fetching {url} (attempt {attempt}): {e}")
            if attempt < max_retries:
                print(f"Retrying in {delay} seconds...")
                time.sleep(delay)
            else:
                print(f"Failed to fetch {url} after {max_retries} attempts.")
    return (idx, None)

# Fetch chapters in parallel and keep order
results = [None] * len(chapter_urls)
with ThreadPoolExecutor(max_workers=8) as executor:
    future_to_idx = {executor.submit(fetch_chapter, (idx, url)): idx for idx, url in enumerate(chapter_urls)}
    for future in as_completed(future_to_idx):
        idx, result = future.result()
        if result:
            results[idx] = result

failed_count = sum(1 for r in results if r is None)
if failed_count:
    print(f"Warning: {failed_count} chapters failed to fetch.")

for item in results:
    if not item:
        continue
    chapter_title, chapter_text = item
    story.append(Paragraph(chapter_title, styles["Heading1"]))
    story.append(Spacer(1, 12))
    for para in chapter_text.split("\n"):
        if para.strip():
            story.append(Paragraph(para, styles["Normal"]))
            story.append(Spacer(1, 6))
    story.append(Spacer(1, 24))

if story:
    doc.build(story)
    print("✅ Done! Check novel.pdf")
else:
    print("⚠️ No chapters were added. PDF was not created.")
