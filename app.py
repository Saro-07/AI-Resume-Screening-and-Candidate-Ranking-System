import streamlit as st
import pandas as pd
import numpy as np
import faiss
import os
import re
from sentence_transformers import SentenceTransformer
import pdfplumber
from docx import Document
from PIL import Image
import pytesseract

# Optional, locally supplied dataset assets. See data/README.md.
BASE_DIR = "data"
INDEX_PATH = os.path.join(BASE_DIR, "indices", "faiss_index.bin")
STRUCT_PATH = os.path.join(BASE_DIR, "parsed_structured", "resumes_structured_canonical.csv")

for key, default in {
    "results": None,
    "selected_resume_id": None,
    "notified_candidates": set(),
    "manual_notified_candidates": set(),
}.items():
    if key not in st.session_state:
        st.session_state[key] = default

@st.cache_resource
def load_system():
    model = SentenceTransformer("all-MiniLM-L6-v2")
    index = faiss.read_index(INDEX_PATH) if os.path.exists(INDEX_PATH) else None
    struct = pd.read_csv(STRUCT_PATH) if os.path.exists(STRUCT_PATH) else None
    return model, index, struct

model, index, struct = load_system()

def extract_text(file):
    try:
        fname = file.name.lower()
        if fname.endswith(".pdf"):
            with pdfplumber.open(file) as pdf:
                return " ".join(page.extract_text() or "" for page in pdf.pages)
        if fname.endswith(".docx"):
            return " ".join(p.text for p in Document(file).paragraphs)
        if fname.endswith((".png", ".jpg", ".jpeg")):
            return pytesseract.image_to_string(Image.open(file))
        return file.read().decode("utf-8", errors="ignore")
    except Exception as exc:
        return f"Error extracting text: {exc}"

def extract_email(text):
    match = re.search(r"[\w\.-]+@[\w\.-]+\.\w+", text)
    return match.group(0) if match else None

def extract_name(text):
    for line in text.split("\n")[:8]:
        clean = re.sub(r"\S+@\S+", "", line)
        clean = re.sub(r"[^A-Za-z\s]", "", clean).strip()
        if 2 <= len(clean.split()) <= 3:
            return clean.title()
    return "Candidate"

def render_original_resume(row):
    st.markdown("---")
    st.markdown("### Original Resume Preview")
    source = row.get("Source")
    ext = row.get("FileType", "").lower()
    if source == "Uploaded":
        file = row.get("FileObj")
        if not file:
            st.warning("File object missing.")
            return
        if ext in ["png", "jpg", "jpeg"]:
            st.image(file, use_container_width=True)
        elif ext == "pdf":
            st.info("PDF preview is not directly supported here. Download it below.")
            st.download_button("Download PDF", file, file.name, mime="application/pdf")
        elif ext == "docx":
            st.download_button("Download DOCX", file, file.name)
        else:
            st.text(row["Text"])
    else:
        path = row.get("FilePath")
        if not path or not os.path.exists(path):
            st.warning("File path not found in the local dataset.")
            return
        if ext in ["png", "jpg", "jpeg"]:
            st.image(path, use_container_width=True)
        else:
            with open(path, "rb") as handle:
                st.download_button("Download file", handle, os.path.basename(path))
            st.text_area("Content Preview", row["Text"], height=300)
    if st.button("Close Preview"):
        st.session_state.selected_resume_id = None
        st.rerun()

st.title("AI Resume Screening & Matching")
st.caption("Transformer-based semantic embeddings with SBERT and FAISS")

with st.sidebar:
    st.header("Settings")
    threshold = st.slider("Shortlist Threshold (%)", 0, 100, 70)
    auto_notify = st.checkbox("Enable Auto Notification", True)
    top_k = st.number_input("Dataset Top-K Results", 1, 100, 10)
    if st.button("Clear Results"):
        st.session_state.results = None
        st.rerun()

if index is None or struct is None:
    st.info("Optional dataset index not found. Uploaded-resume screening is available; add authorized local dataset assets to enable Dataset Resumes mode.")

col1, col2 = st.columns(2)
with col1:
    jd_file = st.file_uploader("Upload Job Description", ["pdf", "txt", "docx"])
with col2:
    resume_files = st.file_uploader(
        "Upload New Resumes",
        ["pdf", "docx", "png", "jpg", "jpeg", "txt"],
        accept_multiple_files=True,
    )

jd_input_text = extract_text(jd_file) if jd_file else ""
jd_text = st.text_area("Confirm Job Description Text", jd_input_text, height=150)
available_modes = ["Uploaded Resumes Only"]
if index is not None and struct is not None:
    available_modes = ["Uploaded Resumes Only", "Dataset Resumes", "Both"]
mode = st.radio("Matching Mode", available_modes, horizontal=True)

if st.button("Run AI Screening"):
    if not jd_text.strip():
        st.error("Job description text is empty.")
    else:
        with st.spinner("Processing embeddings..."):
            jd_emb = model.encode([jd_text], convert_to_numpy=True)
            faiss.normalize_L2(jd_emb)
            results = []

            if mode in ["Dataset Resumes", "Both"] and index is not None and struct is not None:
                scores, indices = index.search(jd_emb, int(top_k))
                for similarity, idx in zip(scores[0], indices[0]):
                    if idx < 0 or idx >= len(struct):
                        continue
                    row = struct.iloc[idx]
                    score = round(float(similarity) * 100, 2)
                    rid = f"ds_{idx}"
                    if auto_notify and score >= threshold:
                        st.session_state.notified_candidates.add(rid)
                    filename = str(row["filename"])
                    results.append({
                        "id": rid,
                        "Source": "Dataset",
                        "Name": extract_name(str(row["raw_text_snippet"])),
                        "Email": extract_email(str(row["raw_text_snippet"])),
                        "Score": score,
                        "Text": str(row["raw_text_snippet"]),
                        "FilePath": os.path.join(BASE_DIR, "parsed_text", filename),
                        "FileType": filename.split(".")[-1],
                    })

            if mode in ["Uploaded Resumes Only", "Both"]:
                for i, uploaded_file in enumerate(resume_files or []):
                    text = extract_text(uploaded_file)
                    if not text.strip():
                        continue
                    embedding = model.encode([text], convert_to_numpy=True)
                    faiss.normalize_L2(embedding)
                    score = round(float(np.dot(jd_emb, embedding.T)[0][0]) * 100, 2)
                    rid = f"up_{i}"
                    if auto_notify and score >= threshold:
                        st.session_state.notified_candidates.add(rid)
                    results.append({
                        "id": rid,
                        "Source": "Uploaded",
                        "Name": extract_name(text),
                        "Email": extract_email(text),
                        "Score": score,
                        "Text": text,
                        "FileObj": uploaded_file,
                        "FileType": uploaded_file.name.split(".")[-1],
                    })

            st.session_state.results = sorted(results, key=lambda item: item["Score"], reverse=True)
            st.rerun()

if st.session_state.results is not None:
    st.divider()
    st.subheader(f"Found {len(st.session_state.results)} candidates")
    for row in st.session_state.results:
        shortlisted = row["Score"] >= threshold
        with st.container(border=True):
            c1, c2, c3 = st.columns([2, 1, 1])
            with c1:
                st.write(f"**{row['Name']}**")
                st.caption(f"Source: {row['Source']} | Email: {row['Email'] or 'N/A'}")
                if row["id"] in st.session_state.notified_candidates or row["id"] in st.session_state.manual_notified_candidates:
                    st.info("Notification marked in this session")
            with c2:
                st.metric("Match", f"{row['Score']}%")
                st.success("Shortlisted") if shortlisted else st.warning("Low Match")
            with c3:
                if st.button("View", key=f"v_{row['id']}"):
                    st.session_state.selected_resume_id = row["id"]
                if st.button("Notify", key=f"n_{row['id']}"):
                    st.session_state.manual_notified_candidates.add(row["id"])
                    st.toast(f"Notification marked for {row['Name']} (no email is sent)")
                    st.rerun()
        if st.session_state.selected_resume_id == row["id"]:
            render_original_resume(row)
