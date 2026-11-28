# Web Mining and Applied NLP Project Report

Web Mining and Applied NLP | Project 06 | Example Report
Agnes Mrutu
## Overview

This project introduces a complete
natural language processing pipeline
for analyzing text extracted from web documents.

The objective to investigate which skills, certifications, and technologies are most frequently requested in analytics and data science job postings. To answer this question, I developed an Extract, Validate, Transform, Analyze, and Load (EVTAL) pipeline that collects job postings from Remote OK, extracts relevant information such as job titles, descriptions, and required qualifications, and applies Natural Language Processing (NLP) techniques to identify demand patterns and emerging workforce trends. The analysis aims to provide insights into the qualifications and technical competencies currently sought by employers in the analytics and data science job market.


## Tools and Methods

The project uses:

- Python for pipeline orchestration and processing.
- Requests for retrieving HTML documents.
- BeautifulSoup for parsing and extracting HTML content.
- spaCy for tokenization and linguistic text processing.
- Pandas for structured data transformation.
- Token counts and type-token ratios for describing vocabulary.
- Matplotlib for token frequency visualizations.
- WordCloud for visual exploration of vocabulary.
- CSV for persistent output.
- Logging for execution records.
- Ruff, ty, and pytest for code verification.
- Zensical and GitHub Pages for published documentation.

The example retrieves an job postings data from Remote OK website.


The pipeline implements five stages:

- **Extract** - retrieve HTML and preserve the raw document.
- **Validate** - verify the expected HTML structure.
- **Transform** - extract metadata, clean text, and engineer NLP features.
- **Analyze** - compute token frequencies and create visualizations.
- **Load** - save the processed dataset to a CSV file.

The Transform stage uses spaCy
with the `en_core_web_sm` English language model.

The example calculates token counts,
unique token counts, type-token ratios,
and other derived text features.

The Analyze stage produces a token frequency chart
and a word cloud.

## Verification

A successful execution displays:

    Pipeline executed successfully!

The pipeline records execution details in a project log.

The following artifacts are created:

- `data/raw/mrutu_raw.html` - original HTML document.
- `data/processed/mrutu_processed.csv` - processed NLP dataset.
- `data/processed/job_posting_top_tokens.png` - token frequency chart.
- `data/processed/job_posting_wordcloud.png` - word cloud visualization.
- `data/processed/job_posting_metrics.csv` - processed job posting metrics.
This project successfully implemented an Extract, Validate, Transform, Analyze, and Load (EVTAL) pipeline to collect and analyze job posting data from Remote OK. The pipeline retrieved HTML content from a job listing webpage, validated the document structure, transformed and analyzed the extracted text using Natural Language Processing (NLP) techniques, and loaded the results into structured CSV outputs.


## Interpretation

During the Extract stage, the pipeline downloaded and stored the source HTML document. The Validate stage confirmed that the page structure was successfully retrieved and contained 5,538 characters of text content. The Transform stage cleaned and tokenized the text, producing 1,188 tokens and 533 unique tokens. The calculated Type-Token Ratio (TTR) was 0.4487, indicating a moderate level of vocabulary diversity within the scraped content. Named Entity Recognition (NER) was also performed to identify organizations, locations, and other entities appearing on the page.

During the Analyze stage, the pipeline generated two visualizations:

![A Top Token Frequency Bar Chart](job_posting_top_tokens.png)
![A Word Cloud Visualization](job_posting_wordcloud.png)

The token frequency analysis identified terms such as remote, jobs, and islands among the most frequently occurring words, although the results were influenced by country flag symbols and other webpage elements that can be further filtered during preprocessing.

Finally, the Load stage exported:

A processed dataset (mrutu_processed.csv)
A metrics summary dataset (job_posting_metrics.csv)

Overall, the pipeline demonstrates a complete EVTAL workflow capable of transforming unstructured web-based job posting data into structured analytical outputs. The project successfully integrated web scraping, text preprocessing, tokenization, Named Entity Recognition, vocabulary analysis, Type-Token Ratio (0.4487) measurement, and visualization techniques to support workforce analytics and NLP-based exploration of online job market data.


[def]: job_posting_wordcloud.png
