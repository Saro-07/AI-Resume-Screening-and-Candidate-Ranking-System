# Optional local dataset assets

The deployed application expects these optional paths when dataset-based screening is enabled:

- `data/indices/faiss_index.bin`
- `data/parsed_structured/resumes_structured_canonical.csv`
- `data/parsed_text/<resume filename>`

These assets are not committed to this repository. The source archive supplied with the project contains resume-derived text and structured candidate information, so it must not be redistributed publicly without explicit permission and a privacy review.

To use Dataset Resumes mode, prepare your own authorized dataset, generate a compatible FAISS index and structured CSV, and place them at the paths above. Otherwise, select Uploaded Resumes Only.
