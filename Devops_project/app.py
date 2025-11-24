from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import chromadb

app = FastAPI()

# Allow frontend to call backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create or load Chroma database
client = chromadb.PersistentClient(path="./db")
collection = client.get_or_create_collection("v100")

# Load knowledge text
with open("knowledge.txt", "r") as f:
    text = f.read()

# Add text to vector store
collection.add(documents=[text], ids=["1"])

@app.post("/ask")
async def ask(question: dict):
    q = question["question"]
    results = collection.query(query_texts=[q], n_results=1)
    answer = results["documents"][0][0]
    return {"answer": answer}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
