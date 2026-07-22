import os
import json
import chromadb
from pathlib import Path

# Initialize ChromaDB client (local persistent storage)
DB_DIR = Path(__file__).parent.parent / "data" / "chromadb"
DB_DIR.mkdir(parents=True, exist_ok=True)

client = chromadb.PersistentClient(path=str(DB_DIR))

# Create or get the collection
collection_name = "legal_knowledge"
collection = client.get_or_create_collection(name=collection_name)

def index_legal_data():
    raw_data_path = Path(__file__).parent.parent / "data" / "raw" / "legal_knowledge.json"
    
    if not raw_data_path.exists():
        print(f"Error: {raw_data_path} not found.")
        return
        
    with open(raw_data_path, "r", encoding="utf-8") as f:
        legal_data = json.load(f)
        
    documents = []
    metadatas = []
    ids = []
    
    for item in legal_data:
        ids.append(item["id"])
        # We combine title and text for the embedding document
        documents.append(f"{item['title']}\n{item['text']}")
        metadatas.append({"title": item["title"], "category": item["category"]})
        
    # Add to ChromaDB
    print(f"Indexing {len(documents)} legal documents into ChromaDB...")
    collection.upsert(
        documents=documents,
        metadatas=metadatas,
        ids=ids
    )
    print("Indexing complete.")

if __name__ == "__main__":
    index_legal_data()
