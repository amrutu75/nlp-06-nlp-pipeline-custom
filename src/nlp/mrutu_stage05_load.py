"""src/nlp/stage05_load.py.

NO EDITS REQUIRED IN THIS FILE (if paths have not changed.)

Source: DataFrame (in this case, a Pandas DataFrame, change if using polars)
Sink: CSV file

Notes:
- This file should not require modification unless you change the DataFrame library.
"""

# ============================================================
# Section 1. Setup and Imports
# ============================================================

import logging
from pathlib import Path

from datafun_toolkit.logger import log_path
import pandas as pd

# ============================================================
# Section 2. Define Run Load Function
# ============================================================


def run_load(
    df: pd.DataFrame,
    processed_csv_path: Path,
    LOG: logging.Logger,
) -> None:
    """Write processed job posting data and summary metrics to CSV sinks.

    Args:
        df (pd.DataFrame):
            Analysis-ready DataFrame.

        processed_csv_path (Path):
            Output path for processed dataset.

        LOG (logging.Logger):
            Logger instance.
    """
    LOG.info("========================")
    LOG.info("STAGE 05: LOAD starting...")
    LOG.info("========================")

    # ============================================================
    # Save processed dataset
    # ============================================================

    df.to_csv(
        processed_csv_path,
        index=False,
    )

    LOG.info("Processed dataset saved.")

    log_path(
        LOG,
        "PROCESSED DATA PATH",
        processed_csv_path,
    )

    # ============================================================
    # Build Metrics DataFrame
    # ============================================================

    row = df.iloc[0]

    metrics = {
        "metric": [
            "word_count",
            "token_count",
            "unique_token_count",
            "type_token_ratio",
            "skill_count",
            "certification_count",
            "technology_count",
        ],
        "value": [
            row.get("word_count", 0),
            row.get("token_count", 0),
            row.get("unique_token_count", 0),
            row.get("type_token_ratio", 0),
            len([x for x in str(row.get("skills", "")).split(",") if x.strip()]),
            len(
                [x for x in str(row.get("certifications", "")).split(",") if x.strip()]
            ),
            len([x for x in str(row.get("technologies", "")).split(",") if x.strip()]),
        ],
    }

    metrics_df = pd.DataFrame(metrics)

    # ============================================================
    # Create metrics file path
    # ============================================================

    metrics_path = processed_csv_path.parent / "job_posting_metrics.csv"

    metrics_df.to_csv(
        metrics_path,
        index=False,
    )

    LOG.info("Metrics dataset saved.")

    log_path(
        LOG,
        "METRICS PATH",
        metrics_path,
    )

    LOG.info(f"Processed records: {len(df)}")

    LOG.info("Load complete.")
