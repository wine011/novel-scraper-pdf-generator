# Novel Chapter Scraper and PDF Generator

This project downloads chapters from a web novel hosted on <Hidden_website_name> and compiles them into a single PDF file.

## How it works

1. **Automatic Chapter URL Collection:**
   - The script fetches the table of contents (TOC) page for a given novel and extracts all chapter URLs.
   - You can process chapters in batches (e.g., 100 at a time) by specifying the `start` and `limit` parameters in `get_chapter_urls`.

2. **Parallel Downloading:**
   - Chapters are downloaded in parallel using Python's `ThreadPoolExecutor` for speed.
   - Each chapter is parsed for its title and content.
   - Failed downloads are retried up to 3 times.

3. **PDF Generation:**
   - Successfully fetched chapters are compiled into a PDF using `reportlab`.
   - The PDF is only created if at least one chapter is successfully fetched.

4. **Error Handling:**
   - If a chapter cannot be fetched or parsed, its HTML is saved as `failed_<chapter_id>.html` for inspection.
   - Warnings are printed for any chapters that fail after all retries.

## How to use

1. Install dependencies:
   ```bash
   pip install requests beautifulsoup4 reportlab
   ```

2. Edit `web_extract.py`:
   - Set the `toc_url` variable to the main page of the novel you want to download.
   - Optionally, adjust the batch size and starting index in your call to `get_chapter_urls`.

3. Run the script:
   ```python3 -m venv venv
   source venv/bin/activate (for macOS/Linux)
   ```
   `pip install -r requirements.txt`
   ```bash
   python web_extract.py
   ```

4. The resulting PDF (`novel.pdf`) will be created in the same directory.

## Notes
- This script is for educational and personal use only. Respect the website's terms of service.
- For very large novels, run the script in batches and merge PDFs if needed.

---

*Made with ChatGPT*
