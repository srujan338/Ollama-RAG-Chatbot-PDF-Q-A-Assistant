# Production-Grade Modular RAG Portal

An enterprise-ready, modular, local Retrieval-Augmented Generation (RAG) chatbot architecture built using **Streamlit**, **ChromaDB**, and **Sentence-Transformers**.

The system operates entirely on local CPU resources with deep semantic search capabilities, zero external API costs, and built-in contextual response boundaries.

---

# 🏗️ Project Architecture & File Structure

Following industry-standard modular software engineering practices, the codebase has been completely refactored to separate concerns instead of relying on a single monolith file.

This makes the system scalable, easy to test, and ready for a production pipeline.

```bash
your-name-rag-app/
├── app.py                 # Main UI entry point and state manager
├── requirements.txt       # All locked Python dependencies
├── README.md              # Project documentation and engineering notes
├── data/
│   └── database.csv       # Optional structured knowledge table
└── utils/
    ├── loader.py          # Document text extraction & recursive chunking logic
    ├── embedder.py        # Vector database & embedding collection setup
    └── retriever.py       # Multi-dimensional vector search & regex response parsing
```

---

# 📄 What document did you use and why?

For testing, stress-testing, and system validation, we utilized a custom **Corporate Operational & Compliance Handbook (PDF)**.

This specific documentation layout was chosen because it contains a dense, challenging mix of:

* **Strict Chronological Milestones:** Exact dates (e.g., operational phase launching November 15, 2026) that test retrieval accuracy.
* **Granular Numerical Statistics:** Explicit counts and ratios (e.g., 1,133 active responses out of 1,212 invited, yielding a 93.5% response rate) segmented into rigid percentage brackets.
* **Conditional Compliance Parameters:** Structural "If/Then" rule statements (e.g., failing to submit logs by Thursday at 1700 hours triggers an automatic standby rotation penalty).

## Engineering Justification

Using a document tightly packed with explicit, deterministic data points makes it incredibly straightforward to verify if the vector engine is pulling authentic factual matches from our database or if it is hallucinating raw data.

---

# ✂️ How does your chunking work?

Feeding entire pages of raw text into a vector space at once creates "semantic noise," causing the chatbot to return huge, irrelevant walls of text.

To solve this, our `utils/loader.py` module runs a custom **Recursive Character Text Chunker**:

### 1. Text Extraction

The module accepts a file pointer from the frontend, uses `pypdf` to parse the document structure page-by-page, and cleans away stray white spaces.

### 2. Fixed-Size Token Windows

The text stream is cut down into clean, targeted mathematical windows capped at roughly **500 characters each**.

This ensures that the vector engine indexes granular topics rather than massive paragraphs.

### 3. Context Preservation (Sliding Overlap)

To prevent words or conceptual ideas from being chopped in half at a boundary, we built a **100-character sliding overlap** between consecutive chunks.

This maintains semantic continuity across boundary lines.

---

# 🧠 Which embedding model did you use?

We implemented the open-source `all-MiniLM-L6-v2` model, initialized through the `SentenceTransformerEmbeddingFunction` framework inside `utils/embedder.py`, and paired it with an in-memory instance of **ChromaDB**.

## Model Dimensions

This model transforms text strings into a **384-dimensional dense vector space**.

## Semantic Vector Capabilities

Instead of running a traditional keyword search (like Ctrl+F), it evaluates the mathematical **cosine similarity** between sentences.

This enables the bot to grasp human synonyms effectively.

### Example

If a user queries about:

> "evaluation numbers"

the vector model understands the underlying semantic meaning and successfully pairs it with a text block containing:

> "score metrics"

## Advanced Context Filtering

Inside `utils/retriever.py`, we added regex-based target boundary rules (`re.split`).

This ensures that if multiple independent Q&A strings are baked into a single 500-character chunk, the retriever cuts off the extra text, preventing topic bleed and keeping the chatbot output sharp.

---

# 💻 How to run locally

Follow these exact environment instructions to spin up the local system sandbox.

## 1. Navigate to the Project Directory

```bash
cd ~/my_first_chatbot
```

## 2. Reactivate the Python Virtual Environment

```bash
source venv/bin/activate
```

## 3. Launch the Streamlit Frontend Web App

```bash
streamlit run app.py
```

## 4. Access the Interface

Open your browser and navigate to:

```text
http://localhost:8501
```

Drop your PDF into the sidebar file workspace, wait for the processing notification, and query the assistant directly in the chat bar.

# 🚀 What would you improve with more time?

If granted a longer engineering runway, we would implement the following architectural upgrades:

## 1. Local LLM Generation Integration

Add a lightweight localized Large Language Model such as **Llama 3** or **Mistral** through an **Ollama pipeline**.

This would allow the system to synthesize natural conversational summaries instead of relying purely on regex-based extraction.

## 2. Persistent Vector Storage

Transition ChromaDB from an in-memory configuration to a persistent disk-backed directory using `PersistentClient`.

This ensures uploaded files remain indexed permanently, even after server restarts.

## 3. Multi-Format Ingestion Pipelines

Expand the file-loading layer to support:

* `.xlsx`
* `.docx`
* `.md`

This would allow ingestion of structured spreadsheets and engineering documentation.

## 4. Hybrid Search Routing

Layer dense semantic vector embeddings together with a lexical **BM25** search algorithm.

This hybrid architecture would significantly improve accuracy for both:

* abstract semantic meanings
* exact serial/code matching

---

# ✅ Tech Stack

* Python
* Streamlit
* ChromaDB
* Sentence Transformers
* PyPDF
* Regex Parsing
* Local CPU Inference

---

# 📌 Key Features

* Fully local execution
* Zero API costs
* Semantic vector retrieval
* Modular architecture
* Recursive chunking
* Context-aware overlap windows
* Regex response boundary control
* Streamlit frontend interface
* CPU-friendly deployment

---
