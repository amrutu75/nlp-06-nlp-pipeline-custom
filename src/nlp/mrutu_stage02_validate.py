"""src/nlp/stage02_validate.py - Validate Stage.

(EDIT YOUR VERSION OF THIS FILE)

Source: Raw HTML string
Sink:   BeautifulSoup object (in memory)

Purpose

  Validates that the expected page structure is present.

Analytical Questions

- What is the top-level structure of the HTML document?
- What elements are present in the document?
- What data types are associated with each field?
- Does the data meet expectations for transformation?

Edit your Python file to:
- inspect the HTML structure for your API,
- validate the presence of required HTML elements,
- confirm the data is usable for your analysis.
"""
# ============================================================
# Section 1. Setup and Imports
# ============================================================

import logging

from bs4 import BeautifulSoup

# ============================================================
# Section 2. Define Run Validate Function
# ============================================================


def run_validate(
    html_content: str,
    LOG: logging.Logger,
) -> BeautifulSoup:
    """Inspect and validate HTML structure.

    Args:
        html_content (str):
            Raw HTML content from the Extract stage.

        LOG (logging.Logger):
            Logger instance.

    Returns:
        BeautifulSoup:
            Validated BeautifulSoup object.
    """
    LOG.info("========================")
    LOG.info("STAGE 02: VALIDATE starting...")
    LOG.info("========================")

    # ============================================================
    # Parse HTML
    # ============================================================

    soup = BeautifulSoup(
        html_content,
        "html.parser",
    )

    LOG.info("HTML STRUCTURE INSPECTION:")

    LOG.info(f"Top-level type: {type(soup).__name__}")

    LOG.info(
        f"Top-level elements: "
        f"{[element.name for element in soup.find_all(recursive=False)]}"
    )

    # ============================================================
    # Validate Basic Structure
    # ============================================================

    job_title = soup.find(["h1", "h2"])

    page_text = soup.get_text(
        separator=" ",
        strip=True,
    )

    LOG.info(
        "VALIDATE: Job title found: %s",
        job_title is not None,
    )

    LOG.info(
        "VALIDATE: Text length: %s characters",
        len(page_text),
    )

    # ============================================================
    # Validation Checks
    # ============================================================

    missing = []

    if not job_title:
        missing.append("job_title")

    if not page_text:
        missing.append("page_text")

    if missing:
        raise ValueError(
            f"VALIDATE: Required content missing: {missing}. "
            "Page structure may have changed."
        )

    LOG.info("VALIDATE: HTML structure is valid.")

    LOG.info("Sink: validated BeautifulSoup object")

    return soup
