# **Resume Screening and Candidate Ranking – Google Colab Notebook**

**Project:** AI Resume Screening and Candidate Ranking System  
**Notebook:** `Resume_Screening_and_Candidate_Ranking.ipynb`  
**Core Technologies:** Python, Sentence Transformers, FAISS, Google Colab

---

## **1. Project Overview**

This notebook implements a **Transformer-Based Semantic Matching System for Resume Screening and Candidate Ranking Using FAISS Indexing**.

It demonstrates how resume documents and job descriptions can be processed, converted into semantic embeddings, and compared to identify relevant candidates based on semantic similarity.

## **2. Key Features**

- Automated resume text extraction and preprocessing.
- Heuristic-based resume information parsing.
- Skill canonicalization and standardization.
- Job description loading and embedding generation.
- Transformer-based resume embeddings.
- FAISS-based similarity search and candidate retrieval.
- Top-K candidate matching for job descriptions.
- Resume screening application and semantic similarity demonstration.
- Dataset statistics and evaluation metrics.

## **3. Notebook Workflow**

The notebook is organized into the following 16 sections:

| No. | Section | Description |
|---|---|---|
| 1 | Environment Setup | Installs and prepares the required libraries. |
| 2 | Mount Drive and Set Paths | Connects Google Drive and configures dataset paths. |
| 3 | Separate Files by Type | Organizes resume files based on their formats. |
| 4 | Parallel Resumable Text Extractor | Extracts resume text using a resumable processing workflow. |
| 5 | Heuristic Parsing | Identifies relevant information from extracted resume text. |
| 6 | Simple Canonical Mapping | Standardizes similar skill names. |
| 7 | Create manifest.csv | Creates a manifest for organizing processed resume records. |
| 8 | Defensive JD Loader + Embedder | Loads job descriptions and generates embeddings. |
| 9 | Resume Embeddings + FAISS Index | Generates resume embeddings and builds the FAISS index. |
| 10 | Top-K Resume Matching | Retrieves and ranks matching resumes for job descriptions. |
| 11 | Resume Screening Application | Implements the resume screening workflow. |
| 12 | Semantic Similarity Demonstration | Demonstrates semantic matching between resumes and job descriptions. |
| 13 | Similarity Analysis | Analyzes similarity results. |
| 14 | Dataset Statistics | Presents statistics about the processed dataset. |
| 15 | Loading Model | Loads the model used in the workflow. |
| 16 | Evaluation Metrics | Performs evaluation and presents performance-related results. |

## **4. Technologies and Libraries**

- **Python** – Main programming language.
- **Google Colab** – Notebook execution environment.
- **Sentence Transformers** – Semantic embedding generation.
- **FAISS** – Efficient similarity search and retrieval.
- **Pandas and NumPy** – Data processing and numerical operations.
- **Scikit-learn** – Machine learning and evaluation utilities.
- **Matplotlib** – Data visualization.
- **Document Processing Libraries** – Resume text extraction and processing.

## **5. How to Run the Notebook**

1. Open the `.ipynb` file using Google Colab.
2. Execute the environment setup section.
3. Mount your Google Drive.
4. Update the dataset paths according to your folder structure.
5. Run the notebook cells sequentially.
6. Review the generated embeddings, candidate matching results, similarity analysis, and evaluation outputs.

## **6. Dataset and Privacy**

The notebook uses external resume and job-description datasets through Google Drive.

**Important:** Dataset files containing candidate information are not included in this public repository to protect personal and confidential data.

Users must provide their own authorized datasets and configure the corresponding paths before execution.

## **7. Project Purpose**

The objective of this project is to explore how transformer-based semantic embeddings and FAISS similarity search can support automated resume screening and candidate ranking.

The notebook provides the implementation workflow, matching demonstrations, and evaluation analysis used in the project.

---

**Note:** Results may vary depending on the dataset, preprocessing configuration, and evaluation setup.
