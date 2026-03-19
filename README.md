# SchemeShield

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Framework](https://img.shields.io/badge/Framework-Streamlit-orange)
![Database](https://img.shields.io/badge/Database-PostgreSQL-blue)
![VectorDB](https://img.shields.io/badge/Vector%20Search-FAISS-green)
![Model](https://img.shields.io/badge/Embeddings-SentenceTransformers-red)
![LLM](https://img.shields.io/badge/LLM-Groq%20%7C%20LLaMA-purple)

A hybrid AI system for detecting suspicious or irregular behavior in government welfare scheme applications — helping users determine whether requests are legitimate, suspicious, or illegal.

---

## Overview

Applicants are often asked for unnecessary payments or documents during welfare scheme processes. SchemeShield analyzes user-reported interactions and classifies them based on rule compliance, supported by actual scheme clauses.

This is a **decision-support system**, not a legal authority.

---

## Architecture

The system follows a **layered, deterministic-first pipeline**, where decision-making is rule-based and LLMs are used only for interpretation and explanation.


User Input
↓
Signal Detection (Regex + heuristics)
↓
Rule Engine (Deterministic verdict)
↓
Clarification Loop (if needed)
↓
Semantic Layer (Embedding-based signal detection)
↓
RAG Retrieval (FAISS + scheme clauses)
↓
LLM Explanation (Groq / LLaMA)
↓
Final Verdict


--------------------------------------------------------*----------------------------------------------------------------------

The rule engine is the source of truth. LLMs are used only for semantic understanding and explanation, ensuring consistency and auditability.

---

## Features

- **Signal Detection** — Identifies explicit and implicit references to payments or unusual requirements  
- **Rule Engine** — Classifies into `LEGAL`, `ILLEGAL`, `HIGH_RISK_SIGNAL`, `NEEDS_MORE_INFO`  
- **Clarification Loop** — Asks follow-up questions when context is insufficient  
- **Semantic Layer** — Detects indirect or disguised corruption signals using embeddings  
- **RAG Retrieval** — Fetches relevant scheme clauses using FAISS + SentenceTransformers  
- **LLM Explanation** — Generates clear, clause-backed reasoning using Groq API  
- **Streamlit UI** — Simple interface for submitting and analyzing complaints  

---

## Project Structure
SCHEME-SHIELD/
│
├── app/                          # UI Layer
│   └── app.py                    # Streamlit entry point
│
├── PIPELINE/                     # Orchestration Layer
│   ├── main_hand.py              # Main pipeline controller
│   ├── clarification.py          # Follow-up logic
│   ├── chunker.py                # Input preprocessing
│   └── pdf_read.py               # PDF parsing (rules ingestion)
│
├── RULE_ENGINE/                  # Core Decision Layer (MOST IMPORTANT)
│   ├── rule_engine.py            # Verdict logic
│   └── rule.py                   # Rule definitions
│
├── REGEX/                        # Fast filtering layer
│   └── detect.py                 # Pattern-based signal detection
│
├── RAG/                          # Retrieval Layer
│   ├── emb.py                    # Embedding generation
│   ├── retriever.py              # FAISS search
│   └── index_builder.py          # Index creation
│
├── llm/                          # LLM Layer (support, not decision)
│   ├── explain.py                # Final explanation generation
│   ├── semantic_layer.py         # Corruption signal detection
│   └── verdict_explainer.py      # Structured reasoning formatting
│
├── DB/                           # Data Layer
│   └── postgres.py               # Scheme rule storage
│
├── MUST/                         # Knowledge Base
│   ├── guidelines/               # Raw scheme PDFs
│   │   └── wb_pension_guidelines.pdf
│   └── schemes/                  # Structured scheme data
│       ├── wb_pension.json
│       ├── kishan_yojna.json
│       ├── clauses.txt
│       └── loder.py              # Data loader
│
├── LOGS/                         # Logging
│   └── logger.py
│
├── main.py                       # Entry point (pipeline trigger)
├── logs.json                     # Sample/test data
├── clauses.pkl                   # Serialized embeddings
├── faiss_index.bin               # Vector index
├── req.txt / requirements.txt
├── .env
├── .gitignore
└── venv/



---

## Setup

'''
git clone https://github.com/your-username/scheme-shield.git
cd scheme-shield

python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

pip install -r requirements.txt
Create a .env file in the root:

GROQ_API_KEY=your_groq_api_key
POSTGRES_URL=your_postgres_url

Build the FAISS index:

python RAG/index_builder.py

Run the application:

streamlit run app/app.py
'''

## Example (1)

Input:
The officer told me I need to pay ₹300 to process my pension application.

Output:
Verdict: ILLEGAL

The scheme does not allow any processing fees. Relevant clause:
"No fee of any kind shall be collected from the beneficiary."
This appears to be an unauthorized request.

## Example (2)
Input:
The officer told me I need to pay something mroe to process my pension application.

Output:
Verdict: NEEDS MORE INFO

FOLLOW UP QUESTION:
ARE YOU INFERING THAT THE OFFICER WAS ASKING MORE MONEY THAN 0 RUPEES (MORE THAN THE ACTUAL GOVT .DOCUMENTED CHARGE)

ANSWER:
YES

VERDICT:
ILLEGAL

The scheme does not allow any processing fees. Relevant clause:
"No fee of any kind shall be collected from the beneficiary."
This appears to be an unauthorized request.

## Limitations

Dependent on completeness of scheme rule database
May miss subtle or uncommon corruption phrasing
RAG quality depends on clause dataset quality
Not a legal authority — informational use only
Limited scheme coverage

## Future Improvements

Automatic scheme detection
Better support for regional/colloquial language
Direct parsing of official PDFs
Confidence scoring for verdicts

## Tech Stack



## Tech Stack

- **Python** — Core development language

### System Architecture
- Hybrid AI System (Rule Engine + RAG + LLM)
- Modular pipeline design for decision flow

### Machine Learning & NLP
- SentenceTransformers (`all-MiniLM-L6-v2`) — semantic embeddings
- Custom semantic corruption detection layer

### Retrieval-Augmented Generation (RAG)
- FAISS — vector similarity search
- Embedding-based clause retrieval system

### Large Language Models
- Groq (LLaMA 3.1)
  - Query expansion
  - Context-aware explanation generation

### Database
- PostgreSQL — structured storage of scheme data and rules

### Frontend
- Streamlit — interactive UI for user queries and system feedback

### Supporting Tools
- psycopg2 — database connectivity
- pickle — vector index metadata storage
- python-dotenv — environment configuration

### DevOps / Workflow
- Git & GitHub — version control
- Virtual environments (venv)
