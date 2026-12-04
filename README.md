# AI Resume Screening and Candidate Ranking System

<p align="center">

**Transformer-Based Semantic Matching for Resume Screening and Candidate Ranking Using FAISS Indexing**

An AI-powered resume screening and job-matching system that uses transformer-based semantic embeddings and FAISS similarity search to identify and rank relevant candidates based on job requirements.

</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![NLP](https://img.shields.io/badge/Domain-NLP-purple)
![Sentence Transformers](https://img.shields.io/badge/Model-Sentence--BERT-green)
![FAISS](https://img.shields.io/badge/Search-FAISS-orange)
![Google Colab](https://img.shields.io/badge/Notebook-Google%20Colab-yellow?logo=googlecolab)
![Status](https://img.shields.io/badge/Project-Research%20Implementation-blue)

</p>

---

## **1. Project Overview**

Traditional resume screening systems often depend on keyword matching and predefined rules. These methods may fail to identify suitable candidates when relevant skills and qualifications are expressed using different words or descriptions.

This project presents an **AI-based Resume Screening and Candidate Ranking System** that uses Natural Language Processing (NLP), Sentence-BERT embeddings, and FAISS similarity search to compare resumes with job descriptions based on their semantic meaning.

The system extracts text from different resume formats, preprocesses the extracted content, converts resumes and job descriptions into numerical embeddings, and calculates semantic similarity to retrieve and rank relevant candidates.

It supports both an existing resume dataset and newly uploaded resumes, providing a practical workflow for initial candidate screening.

### **Key Objectives**

- Automate the initial resume screening process.
- Understand the contextual meaning of resumes and job descriptions.
- Identify relevant candidates beyond exact keyword matching.
- Retrieve and rank candidates using semantic similarity.
- Reduce the manual effort involved in reviewing large resume collections.
- Provide a configurable threshold for candidate shortlisting.

---

## **2. Key Features**

| Feature | Description |
|---|---|
| Multi-format Resume Processing | Supports PDF, DOCX, TXT, and image-based resumes. |
| Text Extraction | Extracts textual information from uploaded documents. |
| OCR Processing | Uses Tesseract OCR for image-based resume text extraction. |
| Text Preprocessing | Cleans and normalizes extracted resume content. |
| Skill Standardization | Maps similar skill expressions to canonical forms. |
| Semantic Embeddings | Generates contextual embeddings using Sentence-BERT. |
| FAISS Indexing | Stores resume vectors for similarity-based retrieval. |
| Job Description Matching | Compares job descriptions against resume representations. |
| Candidate Ranking | Ranks candidates according to similarity scores. |
| Threshold-Based Shortlisting | Identifies candidates who meet a configurable similarity threshold. |
| Resume Preview | Supports reviewing candidate resume documents in the application. |
| Dataset Analysis | Provides dataset statistics and similarity analysis. |

---

## **3. System Architecture**

The proposed system follows a modular, five-layer architecture.

```mermaid
flowchart TD
    A["Input / Data Layer<br/>Existing Resume Dataset<br/>New Resume Uploads<br/>Job Descriptions"]
    B["Preprocessing Layer<br/>PDF / DOCX / TXT Extraction<br/>OCR for Images<br/>Text Cleaning and Normalization"]
    C["Semantic Representation Layer<br/>Sentence-BERT<br/>all-MiniLM-L6-v2<br/>384-Dimensional Embeddings"]
    D["Similarity Matching Layer<br/>L2 Normalization<br/>FAISS IndexFlatIP<br/>Cosine Similarity"]
    E["Decision and Presentation Layer<br/>Candidate Ranking<br/>Threshold-Based Shortlisting<br/>Resume Preview and Status"]

    A --> B
    B --> C
    C --> D
    D --> E
```

### **Architecture Components**

**1. Input / Data Layer**

- Existing resume dataset containing candidate records.
- Newly uploaded resumes in supported document formats.
- Job descriptions provided for candidate matching.

**2. Preprocessing Layer**

- Extracts text from PDF, DOCX, TXT, and image files.
- Uses OCR for scanned or image-based documents.
- Removes unwanted characters, stop words, and unnecessary text.
- Normalizes the extracted content for semantic processing.

**3. Semantic Representation Layer**

- Uses Sentence-BERT to understand contextual meaning.
- Converts resumes and job descriptions into numerical vectors.
- Generates 384-dimensional embeddings using `all-MiniLM-L6-v2`.

**4. Similarity Matching Layer**

- Normalizes the generated embeddings.
- Uses FAISS `IndexFlatIP` for similarity search.
- Calculates similarity between job descriptions and resumes.
- Retrieves the most relevant candidate records.

**5. Decision and Presentation Layer**

- Ranks candidates based on similarity scores.
- Applies a configurable similarity threshold.
- Displays candidate details and selection status.
- Supports resume preview and screening results.

---

## **4. End-to-End Workflow**

```mermaid
flowchart TD
    A["Start"] --> B["Upload / Load Resumes"]
    B --> C["Extract Resume Text"]
    C --> D["Preprocess and Normalize Text"]
    D --> E["Generate Resume Embeddings"]
    E --> F["Build FAISS Vector Index"]
    G["Enter Job Description"] --> H["Generate Job Description Embedding"]
    F --> I["FAISS Similarity Search"]
    H --> I
    I --> J["Calculate Similarity Scores"]
    J --> K["Rank Candidates"]
    K --> L["Apply Similarity Threshold"]
    L --> M["Display Shortlisted Candidates"]
    M --> N["Recruiter Reviews Results"]
```

### **Workflow Explanation**

1. The recruiter provides a job description and the system receives resume documents.
2. The documents are processed to extract readable text.
3. Extracted text is cleaned and normalized.
4. Sentence-BERT generates semantic embeddings for the resumes and job description.
5. Resume embeddings are stored in a FAISS index.
6. The job description embedding is used as the search query.
7. FAISS retrieves the most similar resume records.
8. Candidates are ranked according to their similarity scores.
9. A configurable threshold helps identify candidates for shortlisting.
10. The recruiter reviews the retrieved candidates and makes the final decision.

---

## **5. Technologies and Tools Used**

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Colab | Notebook-based development and experimentation |
| Sentence Transformers | Semantic embedding generation |
| all-MiniLM-L6-v2 | Transformer-based embedding model |
| FAISS | Vector indexing and similarity search |
| NumPy | Numerical computation and vector operations |
| Pandas | Dataset handling and analysis |
| Scikit-learn | Machine learning and evaluation utilities |
| PDFPlumber | PDF text extraction |
| python-docx | DOCX text extraction |
| Pytesseract | OCR-based text extraction |
| Pillow | Image processing |
| Matplotlib | Result visualization |
| Streamlit | Web application interface |

---

## **6. Core Algorithms and Methodologies**

### **6.1 Sentence-BERT (SBERT)**

Sentence-BERT is used to generate semantically meaningful representations of resumes and job descriptions.

The implementation uses:

`all-MiniLM-L6-v2`

- Generates 384-dimensional embeddings.
- Captures contextual relationships between words and sentences.
- Represents resumes and job descriptions in a shared vector space.
- Supports semantic matching even when similar qualifications use different expressions.

### **6.2 FAISS Indexing**

FAISS (Facebook AI Similarity Search) is used to retrieve relevant resume embeddings efficiently.

The implementation uses:

`faiss.IndexFlatIP`

- Performs exact inner-product similarity search.
- Stores normalized resume embeddings.
- Retrieves the most relevant candidate vectors.
- Supports Top-K candidate retrieval.

### **6.3 Cosine Similarity**

Cosine similarity measures the semantic relationship between a resume embedding and a job description embedding.

Because the embeddings are L2-normalized, the inner product returned by FAISS represents cosine similarity.

### **6.4 Threshold-Based Shortlisting**

A configurable similarity threshold is applied to identify candidates for further consideration.

The research implementation describes a default threshold of 70%, which can be adjusted according to recruitment requirements.

The similarity score is a semantic relevance measure, not a probability of hiring success.

---

## **7. Mathematical Foundation**

**Cosine Similarity**

\[
\operatorname{Similarity}(A,B)=
\frac{A\cdot B}{\|A\|\|B\|}
\]

Where:

- \(A\) represents the resume embedding.
- \(B\) represents the job description embedding.
- \(A\cdot B\) represents the dot product.
- \(\|A\|\) and \(\|B\|\) represent vector magnitudes.

For L2-normalized embeddings:

\[
\operatorname{Similarity}(A,B)=A\cdot B
\]

**Candidate Shortlisting**

A candidate can be considered for shortlisting when:

\[
\operatorname{Similarity}(A,B)\geq T
\]

Where \(T\) is the recruiter-configured similarity threshold.

---

## **8. Dataset Description**

The research implementation uses resume and job-description datasets.

| Dataset Stage | Resume Records | Job Descriptions |
|---|---:|---:|
| Initial Dataset | 4,449 | 2,000 |
| After Preprocessing | 3,119 | 2,000 |

The processed resume records are used to generate semantic embeddings and construct the FAISS index.

**Privacy Notice:** The original resume dataset is not included in this public repository because candidate documents and extracted information may contain personal or confidential data. Users must provide their own authorized datasets.

---

## **9. Experimental Results and Evaluation**

The implementation evaluates the system using similarity scores, Top-K retrieval, selection precision, and retrieval efficiency.

### **9.1 FAISS Index Performance**

| Metric | Reported Result |
|---|---:|
| Indexed Resume Records | 3,119 |
| Embedding Dimensions | 384 |
| Recorded Search Time | 0.26 milliseconds |

The recorded search time represents one similarity-search experiment. It does not include the complete document extraction and embedding-generation process.

### **9.2 Top-K Ranking Analysis**

The research implementation reports the following Top-K ranking accuracy:

| Retrieval Level | Reported Ranking Accuracy |
|---|---:|
| Top-5 | 40% |
| Top-10 | 20% |
| Top-20 | 10% |
| Top-50 | 4% |

### **9.3 Selection Precision**

The reported selection precision is:

| Retrieval Level | Reported Precision |
|---|---:|
| Top-5 | 100% |
| Top-10 | 100% |

These values are specific to the experimental dataset and relevance-labeling setup. They should not be interpreted as guaranteed performance across other datasets or recruitment scenarios.

### **9.4 Evaluation Metrics**

The project considers:

- **Similarity Score:** Measures semantic relevance between a resume and job description.
- **Ranking Accuracy:** Examines the placement of relevant candidates in Top-K results.
- **Precision:** Measures the proportion of shortlisted candidates that are relevant.
- **Recall:** Measures the proportion of relevant candidates successfully retrieved.
- **F1-Score:** Provides a combined measure of precision and recall.
- **System Efficiency:** Examines retrieval time and indexed dataset size.

Precision, recall, and F1-score require independently validated relevance labels for reliable measurement.

---

## **10. Traditional vs Proposed Approach**

| Aspect | Traditional Screening | Proposed System |
|---|---|---|
| Matching Method | Keyword and rule-based matching | Semantic similarity matching |
| Context Understanding | Limited | Contextual representation using SBERT |
| Resume Processing | Basic document processing | Multi-format text extraction and preprocessing |
| Matching Representation | Keywords and terms | 384-dimensional embeddings |
| Similarity Search | Conventional matching | FAISS vector search |
| Candidate Ranking | Rule-based or keyword-based | Similarity-score-based ranking |
| Shortlisting | Predefined rules | Configurable similarity threshold |

---

## **11. Application and Deployment**

The project includes a web-based resume screening application that supports the screening of existing resume records and newly uploaded documents.

**Application capabilities described in the research implementation:**

- Resume upload and document processing.
- Job description-based matching.
- Similarity score display.
- Candidate ranking.
- Resume preview.
- Selection status visualization.
- Threshold-based candidate filtering.

**Live Application:** [AI Resume Screening – Hugging Face Spaces](https://huggingface.co/spaces/saymyname-07/ai-resume-screening)

**Repository:** [GitHub – AI Resume Screening and Candidate Ranking System](https://github.com/Saro-07/AI-Resume-Screening-and-Candidate-Ranking-System)

The live application and the Colab research notebook may use different execution configurations. The optional preprocessed dataset and FAISS assets are not included in this public repository.

---

## **12. Repository Structure**

```text
AI-Resume-Screening-and-Candidate-Ranking-System/
│
├── app.py
│
├── requirements.txt
│
├── README.md
│
├── .gitignore
│
├── notebook/
│   ├── README.md
│   └── Resume_Screening_and_Candidate_Ranking.ipynb
│
├── data/
│   └── README.md
│
└── screenshots/
    └── application-preview.png
```

**Folder Description**

- `app.py` – Web application implementation.
- `requirements.txt` – Python dependencies.
- `notebook/` – Google Colab/Jupyter notebook and its documentation.
- `data/` – Instructions for supplying the required dataset and index assets.
- `screenshots/` – Application screenshots and visual references.
- `.gitignore` – Excludes local environments, private datasets, and sensitive files.

---

## **13. Installation and Execution**

### **Prerequisites**

- Python 3.x
- pip
- Git
- Google Colab account (for notebook execution)

### **Clone the Repository**

```bash
git clone https://github.com/Saro-07/AI-Resume-Screening-and-Candidate-Ranking-System.git

cd AI-Resume-Screening-and-Candidate-Ranking-System
```

### **Create a Virtual Environment**

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### **Install Dependencies**

```bash
pip install -r requirements.txt
```

### **Run the Application**

```bash
streamlit run app.py
```

### **Run the Google Colab Notebook**

1. Open the notebook from the `notebook/` directory.
2. Upload or open it in Google Colab.
3. Execute the environment setup cells.
4. Mount Google Drive when prompted.
5. Configure the resume and job-description dataset paths.
6. Execute the notebook cells sequentially.
7. Review the generated embeddings, FAISS search results, candidate rankings, and evaluation outputs.

---

## **14. Limitations**

The current implementation has certain limitations:

- The quality of matching depends on the resume content and job description.
- Embedding generation requires computational resources.
- The research dataset is limited to the available records and experimental setup.
- The current research evaluation uses a single-language dataset.
- Recruiter feedback mechanisms are not incorporated.
- Different recruiters may have different candidate evaluation requirements.
- Semantic similarity alone cannot establish a candidate's complete suitability for a role.
- Further evaluation using independently labeled datasets and additional job categories is required.

The system is designed to support initial resume screening, not replace human recruitment decisions.

---

## **15. Future Enhancements**

Potential improvements include:

- Multilingual resume and job-description processing.
- Recruiter feedback integration.
- Fairness-aware candidate evaluation.
- Improved domain-specific semantic matching.
- Expanded evaluation using independently labeled datasets.
- Additional recruitment criteria and configurable ranking strategies.
- More comprehensive candidate analytics and reporting.

---

## **16. Research Publication**

**Research Title:**  
*Transformer-Based Semantic Matching for Resume Screening and Candidate Ranking Using FAISS Indexing*

The research work documents the system architecture, semantic matching methodology, FAISS indexing approach, implementation, and experimental evaluation.

---

## **17. Contributors**

This project was developed as a collaborative research implementation.

**Research and Development:**  
Contributors from Computer Science, Engineering, Management, and related academic disciplines.

---

## **18. Disclaimer**

This project is intended for academic, research, and demonstration purposes.

Candidate ranking results should be reviewed by human recruiters. Similarity scores should not be treated as definitive hiring decisions. Always use authorized resume datasets and protect candidate personal information.

---

<p align="center">

**Built with Python, Sentence-BERT, FAISS, and NLP**

*Making resume screening more meaningful through semantic understanding.*

</p>
