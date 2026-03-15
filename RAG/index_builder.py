from emb  import embedder
import pickle
import faiss
#--------------------------------------------------------------
with open("MUST/schemes/clauses.txt","r",encoding="utf-8") as f:
    clauses=[line.strip() for line in f.readlines() if line.strip()]
embeddings=embedder(clauses)
dimensions=embeddings.shape[1]
index=faiss.IndexFlatL2(dimensions)
index.add(embeddings)

faiss.write_index(index,"faiss_index.bin")
with open("clauses.pkl","wb") as f:
    pickle.dump(clauses,f)
print("INDEX BUILT SUCCESSFULLY")
    
