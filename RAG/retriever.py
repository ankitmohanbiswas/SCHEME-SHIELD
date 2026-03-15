import faiss
import pickle
from RAG.emb import embedder
#----------------------------------------
index=faiss.read_index("faiss_index.bin")
with open ("clauses.pkl","rb") as f:
    clauses=pickle.load(f)

def retrieve(query,k=3):
    embedded_quer=embedder([query])
    d,i=index.search(embedded_quer,k)
    result= [clauses[i] for i in i[0]]
    return result