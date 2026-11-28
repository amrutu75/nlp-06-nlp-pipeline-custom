"""src/nlp/config.py - Module Configuration.

(Agnes Mrutu, 2026-11-28)

Stores configuration values for the web document EVTL pipeline.
Source: Remote OK  Job Posting page for "Agents of Chaos" (2602.20021)

Purpose

  Store configuration values.

Analytical Questions

- What web page URL should be used as the data source?
- Where should raw and processed data be stored?

Edit your Python file to change:
- PAGE_URL (source of the HTML web page document),
- customize your output file name.
"""

from pathlib import Path

# ============================================================
# API CONFIGURATION
# ============================================================

# Customized app, change the URL to work with a different page.
PAGE_URL: str = "https://remoteok.com/remote-data-analyst-jobs"

# Let them know who we are (and that we're doing educational web mining).
HTTP_REQUEST_HEADERS: dict = {
    "User-Agent": "Mozilla/5.0 (educational-use; web-mining-course)"
}

# ============================================================
# PATH CONFIGURATION
# ============================================================

ROOT_PATH: Path = Path.cwd()
DATA_PATH: Path = ROOT_PATH / "data"
RAW_PATH: Path = DATA_PATH / "raw"
PROCESSED_PATH: Path = DATA_PATH / "processed"

# Customized app, change the output file names from case_
# to something that represents YOUR custom project.
RAW_HTML_PATH: Path = RAW_PATH / "mrutu_raw.html"
PROCESSED_CSV_PATH: Path = PROCESSED_PATH / "mrutu_processed.csv"
