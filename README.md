# SchemeShield

A hybrid AI system for detecting suspicious or irregular behavior in government welfare scheme applications — built to help applicants figure out if what they're being asked to do is actually required.

---

## What This Is

When people apply for government welfare schemes (pensions, ration cards, housing benefits, etc.), they sometimes get asked for things that aren't actually required — informal payments, unnecessary documents, or vague "processing arrangements". Most applicants don't know whether these requests are legitimate or not.

SchemeShield takes a complaint or description of an interaction and runs it through a pipeline to determine whether the reported behavior appears to be compliant with scheme rules, suspicious, or outright illegal. The output includes a verdict and a plain-language explanation grounded in actual scheme clauses.

This isn't a legal authority. It's a structured analysis tool that tries to give applicants some clarity before they decide what to do next.

---

## How It Works

The system is not just an LLM prompt, the decision logic is deterministic and rule-based;
the LLM is only used for semantic interpretation and generating readable explanations.
the decisions are taken based on the RULE ENGINE.
```
User Input
  → Signal Detection         (payment/document signals)
  → Rule Engine              (LEGAL / ILLEGAL / HIGH_RISK / NEEDS_MORE_INFO)
  → Clarification Loop       (follow-up questions if evidence is weak)
  → Semantic Corruption Layer (embedding-based detection of implicit language or any sort of bribery)
  → RAG Clause Retrieval     (FAISS search over scheme clause embeddings)
  → LLM Explanation Layer    (Groq API generates the final explanation)
  → Final Verdict
```

The reason for this design: LLMs are unreliable as decision-makers for something like this. They hallucinate, they hedge, and they don't reliably enforce rules. Keeping the decision layer deterministic and using the LLM only for explanation and semantic fuzzing gives you more consistent and auditable results.

---

## Features

**Signal Detection**  
Parses user input for explicit or implicit references to money, fees, or unusual document requirements. This covers both direct language ("pay ₹500") and softer signals ("make some arrangement").

**Rule Engine**  
Checks detected signals against known scheme rules. Returns one of four verdicts:
- `LEGAL` — the request appears to be within scheme rules
- `ILLEGAL` — a clear rule violation was detected
- `HIGH_RISK_SIGNAL` — something suspicious was detected, but not definitively illegal
- `NEEDS_MORE_INFO` — not enough context to make a call

**Clarification Loop**  
If the initial verdict is `NEEDS_MORE_INFO` or the signal confidence is low, the system generates targeted follow-up questions to get more context before finalizing the verdict.

**RAG Clause Retrieval**  
Relevant scheme clauses are pulled from a FAISS index using SentenceTransformer embeddings. These clauses are used to ground the LLM explanation in actual policy text rather than general knowledge.

**LLM Explanation Layer**  
The Groq API takes the verdict, the retrieved clauses, and the original complaint, and generates a clear explanation of why the system reached its conclusion.

**Streamlit Interface**  
A simple web UI for entering complaints and reading the analysis. Nothing fancy — just a form and a result panel.

---

## Project Structure

```
SCHEME-SHIELD/
│
├── app/
│   └── app.py              # Streamlit entry point
│
├── RAG/
│   ├── emb.py              # Embedding generation
│   ├── retriever.py        # FAISS query logic
│   └── index_builder.py    # Builds the FAISS index from clause data
│
├── DB/
│   └── postgres.py         # Scheme rule storage and queries
│
├── llm/
│   ├── explain.py          # Final explanation generation (Groq)
│   └── semantic_layer.py   # Embedding-based corruption signal detection
│
├── rule_engine.py          # Core verdict logic
├── detect.py               # Signal detection (money, documents, etc.)
├── clarification.py        # Follow-up question generation
├── main.py                 # Pipeline orchestration
└── requirements.txt
```

---

## Setup

**Clone the repo**
```bash
git clone https://github.com/your-username/scheme-shield.git
cd scheme-shield
```

**Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

**Install dependencies**
```bash
pip install -r requirements.txt
```

**Set environment variables**

Create a `.env` file in the root:
```
GROQ_API_KEY=your_groq_api_key
POSTGRES_URL=postgresql://user:password@localhost:5432/schemeshield
```

**Build the FAISS index**
```bash
python RAG/index_builder.py
```
This needs to be run once (or whenever the clause dataset changes) to populate the vector index.

**Run the app**
```bash
streamlit run app/app.py
```

---

## Example

**Input:**
> "The officer told me I need to pay ₹300 to process my old age pension application."

**Output:**
```
Verdict: ILLEGAL

The Old Age Pension scheme does not permit any processing fees to be
charged to applicants. Clause 7(b) of the scheme guidelines states:
"No fee of any kind shall be collected from the beneficiary at any
stage of application or verification."

This request appears to be an unauthorized demand. You may file a
complaint with the scheme's grievance portal or the district welfare office.
```

---

## Limitations

- The system's accuracy is directly tied to the quality and completeness of the scheme rule database. If a scheme isn't in the database, it can't be analyzed.
- Semantic detection can miss subtle or indirect corruption language, especially phrasing that doesn't resemble training examples.
- RAG retrieval is only as good as the clause dataset. Missing or poorly formatted clauses will lead to weaker explanations.
- This is not a legal tool and should not be treated as one. Verdicts are for informational purposes only.
- Currently only supports a limited set of schemes. Coverage depends on what's been loaded into the database.

---

## Possible Next Steps

- Support for multiple schemes with automatic scheme identification from the complaint text
- Better handling of regional and colloquial language for corruption signals (in process) 
- Parsing scheme rules directly from official PDFs rather than manual entry
- Confidence scoring on verdicts to make uncertainty more explicit

---

## Stack

- Python
- Streamlit
- PostgreSQL
- FAISS
- SentenceTransformers
- Groq API
