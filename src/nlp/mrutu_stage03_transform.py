"""stage03_transform.py.

(EDIT YOUR VERSION OF THIS FILE)

Source: validated BeautifulSoup object
Sink:   analysis-ready Pandas DataFrame

NOTE: We use Pandas for consistency with Module 5.
You may use Polars or another library if you prefer.
The pipeline pattern is identical; only the DataFrame API differs.

======================================================================
THE ANALYST WORKFLOW: Transform is not a single step
======================================================================

In a real NLP project, Transform is an iterative loop, not a
linear sequence of operations.

The loop looks like this:

  inspect → clean → inspect → engineer → inspect → clean → repeat

We need to inspect the data to know what cleaning is needed.
We inspect the cleaner data and begin to engineer additional features.
We inspect again to see how the cleaning worked and do more as needed.

This loop continues until the data is analysis-ready,
meaning a model or analyst could use the data without being misled
by noise, inconsistency, or missing signal.

This transform module is the SETTLED VERSION of that loop.
It captures decisions that survived inspection.
It does not show the full iterative process.
You should run it, inspect the logged output at each substage,
and ask yourself:

  - Does this look cleaner than the previous step?
  - Is there still noise I should remove?
  - Am I losing signal I want to keep?
  - What derived features would help a model or analyst?

The answers often suggest more work and that increases value.
That's our workflow in action.

======================================================================
MODERN LLM Tools
======================================================================

Modern LLM tools are powerful, but only as good as the data provided.

`Garbage in, garbage out` is not a cliche.
It's why good data analysts are still very much needed.

A valuable analyst is one who understands:
  - why text needs cleaning before analysis
  - what signal looks like vs what noise looks like
  - how to inspect, iterate, and improve data quality
  - how to document those decisions so they are reproducible

The goal in this stage is to develop the judgment to know when a DataFrame
is ready for use, and to professionally document why choices were made.

Sound judgment is critical for an analyst.

======================================================================
THIS STAGE
======================================================================

This stage runs substages, each logged separately:

  Extract fields from the validated HTML into a raw DataFrame.
       Inspect: does the raw data look right?

  Clean and normalize the text fields.
       Inspect: is the text cleaner? Did we lose anything we needed?

  Engineer derived features (tokens, word count, frequency).
       Inspect: do the derived fields add signal for downstream analysis?

The final DataFrame is the settled result of these three passes.

======================================================================
PURPOSE AND ANALYTICAL QUESTIONS
======================================================================

Purpose

  Transform validated HTML into a clean, analysis-ready DataFrame.

Analytical Questions

  - What does the raw extracted text look like before cleaning?
  - What noise is present and how should it be removed?
  - What derived features would support NLP analysis?
  - How does the cleaned text differ from the raw text?
  - Is the DataFrame genuinely ready for downstream use?

Edit your Python file to:
  - inspect your own extracted text carefully
  - apply cleaning steps appropriate to the data
  - engineer features that support the analytical goals
  - document every decision with a comment explaining why
"""
# ============================================================
# Section 1. Setup and Imports
# ============================================================

import logging
import re

from bs4 import BeautifulSoup, Tag
import pandas as pd
import spacy

# Load spaCy model
nlp = spacy.load("en_core_web_sm")


# ============================================================
# Section 2. Define Helper Functions
# ============================================================


def _get_text(
    element: Tag | None,
    strip_prefix: str = "",
    separator: str = "",
) -> str:
    """Return element text or 'unknown'."""
    if element is None:
        return "unknown"

    text = element.get_text(
        separator=separator,
        strip=True,
    )

    return text.replace(strip_prefix, "").strip() if strip_prefix else text


def _clean_text(
    text: str,
    nlp_model: spacy.language.Language,
) -> str:
    """Clean and normalize text for NLP analysis."""
    # Remove emojis, flags, and regional indicators
    text = re.sub(
        r"[\U0001F1E0-\U0001FFFF]",
        "",
        text,
    )

    text = text.lower()

    doc = nlp_model(text)

    cleaned = " ".join(
        token.text
        for token in doc
        if (
            token.is_alpha
            and not token.is_stop
            and not token.is_punct
            and not token.is_space
        )
    )

    return cleaned


# ============================================================
# Section 3. Define Run Transform Function
# ============================================================


def run_transform(
    soup: BeautifulSoup,
    LOG: logging.Logger,
) -> pd.DataFrame:
    """Transform job posting HTML into an analysis-ready DataFrame."""
    LOG.info("========================")
    LOG.info("STAGE 03: TRANSFORM starting...")
    LOG.info("========================")

    LOG.info("Extracting job posting information from HTML")

    # ============================================================
    # PHASE 3.1: Extract Raw Fields
    # ============================================================

    LOG.info("========================")
    LOG.info("PHASE 3.1: Extract raw fields")
    LOG.info("========================")

    # Job title
    job_title_tag = soup.find("h1")
    job_title = _get_text(job_title_tag)

    LOG.info(f"Extracted job title: {job_title}")

    # Company
    company_tag = soup.find("h2")
    company = _get_text(company_tag)

    LOG.info(f"Extracted company: {company}")

    # Entire job description
    job_description_raw = soup.get_text(separator=" ", strip=True)

    LOG.info(f"Extracted job description: {job_description_raw[:150]}...")

    # ============================================================
    # PHASE 3.2: Clean Job Description
    # ============================================================

    LOG.info("========================")
    LOG.info("PHASE 3.2: Clean and normalize text")
    LOG.info("========================")

    job_description_clean = (
        _clean_text(job_description_raw, nlp)
        if job_description_raw != "unknown"
        else "unknown"
    )

    LOG.info(f"Clean description preview: {job_description_clean[:150]}...")

    # ============================================================
    # PHASE 3.3: NLP Feature Engineering
    # ============================================================

    LOG.info("========================")
    LOG.info("PHASE 3.3: Engineer derived features")
    LOG.info("========================")

    skills_catalog = [
        "python",
        "sql",
        "r",
        "excel",
        "tableau",
        "power bi",
        "statistics",
        "machine learning",
        "data visualization",
        "pandas",
        "numpy",
        "etl",
        "data mining",
    ]

    certification_catalog = [
        "aws certified",
        "azure certification",
        "google cloud certification",
        "pmp",
        "cfa",
        "certified analytics professional",
    ]

    technology_catalog = [
        "python",
        "sql",
        "aws",
        "azure",
        "google cloud",
        "snowflake",
        "spark",
        "tableau",
        "power bi",
        "databricks",
        "github",
    ]

    text_lower = job_description_raw.lower()

    skills_found = [skill for skill in skills_catalog if skill in text_lower]

    certifications_found = [
        cert for cert in certification_catalog if cert in text_lower
    ]

    technologies_found = [tech for tech in technology_catalog if tech in text_lower]

    LOG.info(f"Skills found: {skills_found}")
    LOG.info(f"Certifications found: {certifications_found}")
    LOG.info(f"Technologies found: {technologies_found}")

    # ============================================================
    # NLP Features
    # ============================================================

    tokens = job_description_clean.split() if job_description_clean != "unknown" else []

    token_count = len(tokens)

    unique_token_count = len(set(tokens))

    type_token_ratio = (
        round(unique_token_count / token_count, 4) if token_count > 0 else 0.0
    )

    word_count = (
        len(job_description_raw.split()) if job_description_raw != "unknown" else 0
    )

    # ============================================================
    # Named Entity Recognition
    # ============================================================

    doc = nlp(job_description_raw)

    entities = [f"{ent.text} ({ent.label_})" for ent in doc.ents]

    LOG.info(f"Named Entities Extracted: {entities[:10]}")

    # ============================================================
    # Build Record
    # ============================================================

    LOG.info("========================")
    LOG.info("PHASE 3.4: Create DataFrame")
    LOG.info("========================")

    record = {
        "job_title": job_title,
        "company": company,
        "job_description_raw": job_description_raw,
        "job_description_clean": job_description_clean,
        "skills": ", ".join(skills_found),
        "certifications": ", ".join(certifications_found),
        "technologies": ", ".join(technologies_found),
        "tokens": " ".join(tokens),
        "word_count": word_count,
        "token_count": token_count,
        "unique_token_count": unique_token_count,
        "type_token_ratio": type_token_ratio,
        "named_entities": "; ".join(entities),
    }

    df = pd.DataFrame([record])

    LOG.info(f"Created DataFrame with {len(df)} row and {len(df.columns)} columns")

    LOG.info(f"Job Title: {job_title}")
    LOG.info(f"Company: {company}")
    LOG.info(f"Token Count: {token_count}")
    LOG.info(f"Type-Token Ratio: {type_token_ratio}")

    LOG.info("DataFrame columns:")
    LOG.info(list(df.columns))

    LOG.info("Sink: Pandas DataFrame created")
    LOG.info("Transformation complete.")

    return df
