# AI Resume Screening and Candidate Ranking System

A Streamlit application for matching resumes to a job description using Sentence-BERT embeddings and FAISS similarity search.

## Features

- Upload a job description as PDF, DOCX, or TXT.
- Upload resumes as PDF, DOCX, PNG, JPG/JPEG, or TXT.
- Compare uploaded resumes, an optional prepared resume dataset, or both.
- Rank candidates by semantic similarity score.
- Set a shortlist threshold and inspect resume previews.
- Use the optional FAISS index for searching a prepared dataset.

## Technology

- Python, Streamlit
- Sentence-Transformers: `all-MiniLM-L6-v2`
- FAISS, NumPy, Pandas
- pdfplumber, python-docx, Pillow, pytesseract

## Repository contents

- `app.py`: Streamlit application.
- `requirements.txt`: Python dependencies.
- `notebooks/`: notebook workflow (to be added after cleanup and privacy review).
- `data/README.md`: instructions for optional local dataset assets.

## Run locally

1. Create and activate a Python virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the application:

   ```bash
   streamlit run app.py
   ```

The app loads the Sentence-BERT model `all-MiniLM-L6-v2` on first run. An internet connection may be required to download it.

## Optional dataset mode

The Hugging Face deployment uses a prepared dataset archive containing a FAISS index and structured resume metadata. That archive is intentionally **not included** in this repository because it contains resume-derived personal data.

To enable dataset-based matching, place your own authorized, appropriately anonymized dataset assets in the paths described in `data/README.md`. Without those assets, use **Uploaded Resumes Only** mode.

## Important notes

- Similarity scores are semantic similarity indicators, not validated hiring probabilities or proof that a candidate is qualified.
- Human review should be part of every hiring decision. Do not use automated scores as the sole basis for rejecting candidates.
- The current **Notify** button displays an in-app toast and updates the session display; it does not send an email or external notification.
- OCR for image resumes requires the Tesseract OCR engine to be installed on the system. On Windows, install Tesseract separately and ensure it is available on PATH.

## Original deployment

The application was deployed as a Hugging Face Space: https://huggingface.co/spaces/saymyname-07/ai-resume-screening

## Data and privacy

Do not commit real resumes, candidate names, email addresses, phone numbers, parsed resume text, private datasets, model indexes derived from private data, API keys, or credentials. Only use data that you have permission to process and redistribute.

## Academic use

This repository contains the application source and supporting code. The related research paper is intentionally not included.
