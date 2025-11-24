import os
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
import pickle

# -----------------------------------
# Load Model (Offline Mode)
# -----------------------------------
os.environ["TRANSFORMERS_OFFLINE"] = "1"
os.environ["HF_HOME"] = "./model_cache"

model = SentenceTransformer(
    "sentence-transformers/paraphrase-MiniLM-L3-v2",
    cache_folder="./model_cache"
)

# -----------------------------------
# Read Knowledge File
# -----------------------------------
with open("knowledge.txt", "r", encoding="utf-8") as f:
    text = f.read()

# -----------------------------------
# Split text into chunks
# -----------------------------------
def split_into_chunks(text, max_words=200):
    words = text.split()
    chunks = []
    chunk = []

    for w in words:
        chunk.append(w)
        if len(chunk) >= max_words:
            chunks.append(" ".join(chunk))
            chunk = []

    if chunk:
        chunks.append(" ".join(chunk))

    return chunks

chunks = split_into_chunks(text)

# -----------------------------------
# Generate Embeddings
# -----------------------------------
emb = model.encode(chunks)
emb = np.asarray(emb).astype("float32")

# -----------------------------------
# Create FAISS Index
# -----------------------------------
dimension = emb.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(emb)

# -----------------------------------
# Save FAISS + Chunks
# -----------------------------------
faiss.write_index(index, "faiss_index.bin")

with open("chunks.pkl", "wb") as f:
    pickle.dump(chunks, f)

print("Done. Indexed:", len(chunks))


       