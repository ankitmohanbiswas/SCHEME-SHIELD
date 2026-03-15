from sentence_transformers import SentenceTransformer
from PIPELINE.pdf_read import load_pdf
import faiss
import pickle
from PIPELINE.chunker import chunk_texts

model=SentenceTransformer("all-MiniLM-L6-v2")

def embedder(text):
    embeddings=model.encode(text)
    return embeddings.astype("float32")

def ingest_the_pdfs(p):
    text=load_pdf(p)
    chunks=chunk_texts(text=text)
    embeddings=embedder(chunks)
    dimensions=embeddings.shape[1]

    index=faiss.IndexFlatL2(dimensions)
    index.add(embeddings)
    
