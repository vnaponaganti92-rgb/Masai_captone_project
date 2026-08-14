from pathlib import Path
import chromadb
from sentence_transformers import SentenceTransformer


# ---------------------------------------------------------
# PATHS
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DOCS_DIR = BASE_DIR / "docs"
CHROMA_DIR = BASE_DIR / "chroma_db"


# ---------------------------------------------------------
# LOAD EMBEDDING MODEL
# ---------------------------------------------------------

print("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")
print("Embedding model loaded.")


# ---------------------------------------------------------
# CONNECT TO CHROMADB
# ---------------------------------------------------------

client = chromadb.PersistentClient(path=str(CHROMA_DIR))

collection = client.get_or_create_collection(
    name="zepto_policies",
    metadata={"hnsw:space": "cosine"}
)


# ---------------------------------------------------------
# LOAD DOCUMENTS
# ---------------------------------------------------------

documents = []
ids = []
metadatas = []

for file_path in sorted(DOCS_DIR.glob("doc_*.txt")):

    text = file_path.read_text(encoding="utf-8").strip()

    if not text:
        continue

    documents.append(text)

    # Example: doc_01.txt
    document_id = file_path.stem
    ids.append(document_id)

    metadatas.append({
        "source": document_id,
        "filename": file_path.name
    })


print(f"Documents loaded: {len(documents)}")


# ---------------------------------------------------------
# CREATE EMBEDDINGS
# ---------------------------------------------------------

print("Creating embeddings...")

embeddings = model.encode(
    documents,
    normalize_embeddings=True
).tolist()

print(f"Embeddings created: {len(embeddings)}")


# ---------------------------------------------------------
# STORE IN CHROMADB
# ---------------------------------------------------------

collection.upsert(
    ids=ids,
    documents=documents,
    embeddings=embeddings,
    metadatas=metadatas
)


# ---------------------------------------------------------
# VERIFY
# ---------------------------------------------------------

count = collection.count()

print()
print("=" * 60)
print("TASK 1 - INGESTION COMPLETED")
print("=" * 60)

print(f"Documents stored in ChromaDB: {count}")
print(f"Collection name: {collection.name}")
print(f"Database location: {CHROMA_DIR}")

print()
print("Stored document IDs:")
for document_id in ids:
    print(f" - {document_id}")

print()
print("SUCCESS: Documents embedded and stored in ChromaDB.")