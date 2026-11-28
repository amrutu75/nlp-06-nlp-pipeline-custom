"""stage04_analyze.py.

(MODIFY YOUR VERSION OF THIS FILE)

Source: analysis-ready Pandas DataFrame (from Transform stage)
Sink:   visualizations saved to data/processed/

======================================================================
THE ANALYST WORKFLOW: Analyze means look, not just calculate
======================================================================

Engineered features have no value until someone looks at them.

The Analyze stage makes the data visible:

  - frequency distributions show which words dominate the text
  - word clouds give an immediate gestalt of the content
  - bar charts allow comparison across documents or categories

In a single-document pipeline like this one, analysis is exploratory:
you are asking "what is in here?" before deciding what to do with it.

In a multi-document pipeline (Module 7 and beyond), analysis becomes
comparative: "how does this document differ from others?"

The same tools apply in both cases. The questions change.

======================================================================
PURPOSE AND ANALYTICAL QUESTIONS
======================================================================

Purpose

  Compute frequency distributions and produce visualizations
  that surface patterns in the cleaned text.

Analytical Questions

  - Which words appear most frequently in the cleaned abstract?
  - Does the frequency distribution look meaningful or noisy?
  - Does the word cloud reflect the actual topic of the paper?
  - What does the type-token ratio tell us about vocabulary richness?
  - Would a different cleaning strategy change the results?

Edit your Python file to:
  - adjust the number of top tokens shown
  - add additional visualizations
  - compare results across multiple documents
  - document what the visualizations reveal about your data
"""

# ============================================================
# Section 1. Setup and Imports
# ============================================================

from collections import Counter
import logging
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from wordcloud import WordCloud

# ============================================================
# Section 2. Define Helper Functions
# ============================================================


def _plot_top_tokens(
    tokens: list[str],
    top_n: int,
    output_path: Path,
    title: str,
    LOG: logging.Logger,
) -> None:
    """Plot a horizontal bar chart of most frequent tokens."""
    counter = Counter(tokens)
    most_common = counter.most_common(top_n)

    if not most_common:
        LOG.warning("No tokens available for plotting.")
        return

    words, counts = zip(*most_common)

    _, ax = plt.subplots(figsize=(10, 6))

    ax.barh(
        list(reversed(words)),
        list(reversed(counts)),
        color="steelblue",
    )

    ax.set_xlabel("Frequency")
    ax.set_title(title)

    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()

    LOG.info(f"Saved chart to {output_path}")


def _plot_wordcloud(
    text: str,
    output_path: Path,
    title: str,
    LOG: logging.Logger,
) -> None:
    """Generate and save a word cloud."""
    if not text:
        LOG.warning("No text available for word cloud.")
        return

    wc = WordCloud(
        width=1000,
        height=600,
        background_color="white",
        max_words=100,
        colormap="viridis",
    ).generate(text)

    _, ax = plt.subplots(figsize=(12, 6))

    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")
    ax.set_title(title)

    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()

    LOG.info(f"Saved word cloud to {output_path}")


# ============================================================
# Section 3. Define Analyze Function
# ============================================================


def run_analyze(
    df: pd.DataFrame,
    LOG: logging.Logger,
    output_dir: Path = Path("data/processed"),
    top_n: int = 20,
) -> None:
    """Analyze transformed job posting data and generate visualizations.

    Args:
        df (pd.DataFrame):
            Analysis-ready DataFrame.

        LOG (logging.Logger):
            Logger instance.

        output_dir (Path):
            Directory used to save images.

        top_n (int):
            Number of top tokens to display.
    """
    LOG.info("========================")
    LOG.info("STAGE 04: ANALYZE starting...")
    LOG.info("========================")

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    # ============================================================
    # Phase 4.1: Retrieve Data
    # ============================================================

    LOG.info("========================")
    LOG.info("PHASE 4.1: Extract analysis fields")
    LOG.info("========================")

    row = df.iloc[0]

    job_title = str(row.get("job_title", "unknown"))

    company = str(row.get("company", "unknown"))

    tokens_str = str(row.get("tokens", ""))

    token_count = int(row.get("token_count", 0))

    unique_token_count = int(row.get("unique_token_count", 0))

    type_token_ratio = float(row.get("type_token_ratio", 0.0))

    tokens = tokens_str.split() if tokens_str else []

    LOG.info(f"Job Title: {job_title}")
    LOG.info(f"Company: {company}")
    LOG.info(f"Token Count: {token_count}")
    LOG.info(f"Unique Token Count: {unique_token_count}")
    LOG.info(f"Type-Token Ratio: {type_token_ratio}")

    # ============================================================
    # Phase 4.2: Token Frequency Chart
    # ============================================================

    LOG.info("========================")
    LOG.info("PHASE 4.2: Token Frequency Analysis")
    LOG.info("========================")

    _plot_top_tokens(
        tokens=tokens,
        top_n=top_n,
        output_path=(output_dir / "job_posting_top_tokens.png"),
        title=f"Top {top_n} Job Posting Terms",
        LOG=LOG,
    )

    # ============================================================
    # Phase 4.3: Word Cloud
    # ============================================================

    LOG.info("========================")
    LOG.info("PHASE 4.3: Word Cloud")
    LOG.info("========================")

    _plot_wordcloud(
        text=tokens_str,
        output_path=(output_dir / "job_posting_wordcloud.png"),
        title="Job Posting Word Cloud",
        LOG=LOG,
    )

    # ============================================================
    # Phase 4.4: Top Tokens
    # ============================================================

    LOG.info("========================")
    LOG.info("PHASE 4.4: Top Token Summary")
    LOG.info("========================")

    counter = Counter(tokens)

    for rank, (word, count) in enumerate(
        counter.most_common(top_n),
        start=1,
    ):
        LOG.info(f"{rank:>2}. {word:<25} {count}")

    LOG.info("========================")
    LOG.info("ANALYSIS COMPLETE")
    LOG.info("========================")

    LOG.info("Generated visualizations:")
    LOG.info(f"- {output_dir / 'job_posting_top_tokens.png'}")
    LOG.info(f"- {output_dir / 'job_posting_wordcloud.png'}")

    LOG.info("Sink: visualizations saved to data/processed/")
