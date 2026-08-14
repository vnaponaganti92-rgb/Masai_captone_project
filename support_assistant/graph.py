from pathlib import Path
from typing import TypedDict

import chromadb
from sentence_transformers import SentenceTransformer
from langgraph.graph import StateGraph, START, END

from support_assistant.schemas import SupportResponse


# ============================================================
# PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
CHROMA_DIR = BASE_DIR / "chroma_db"


# ============================================================
# EMBEDDING MODEL
# ============================================================

print("Loading embedding model...")

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

print("Embedding model loaded.")


# ============================================================
# CHROMADB
# ============================================================

client = chromadb.PersistentClient(
    path=str(CHROMA_DIR)
)

collection = client.get_collection(
    name="zepto_policies"
)

print(f"ChromaDB collection loaded: {collection.name}")
print(f"Documents available: {collection.count()}")


# ============================================================
# STATE
# ============================================================

class SupportState(TypedDict, total=False):
    query: str
    intent: str
    answer: str
    sources: list[str]
    confidence: float
    retrieved_documents: list[str]


# ============================================================
# NODE 1 — CLASSIFY INTENT
# ============================================================

def classify_intent(state: SupportState):

    query = state["query"].lower()

    policy_keywords = [
        "delivery",
        "return",
        "refund",
        "membership",
        "tracking",
        "cancel",
        "gift card",
        "support hours",
    ]

    if any(keyword in query for keyword in policy_keywords):
        intent = "policy_question"
    else:
        intent = "general_question"

    print(f"\nIntent classified as: {intent}")

    return {
        "intent": intent
    }


# ============================================================
# NODE 2 — RETRIEVE AND ANSWER
# ============================================================

def retrieve_and_answer(state: SupportState):

    query = state["query"]

    print("\nRetrieving documents from ChromaDB...")

    # --------------------------------------------------------
    # Create query embedding
    # --------------------------------------------------------

    query_embedding = embedding_model.encode(
        query,
        normalize_embeddings=True
    ).tolist()

    # --------------------------------------------------------
    # Retrieve top 3 chunks
    # --------------------------------------------------------

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    documents = results["documents"][0]
    ids = results["ids"][0]

    print("Retrieved documents:")

    for document_id in ids:
        print(f" - {document_id}")

    # --------------------------------------------------------
    # Top retrieved chunk
    # --------------------------------------------------------

    top_chunk = documents[0]

    # --------------------------------------------------------
    # Required MOCK mode answer
    # --------------------------------------------------------

    answer = (
        f"Based on the retrieved context: "
        f"{top_chunk[:200]}"
    )

    # --------------------------------------------------------
    # Validate final response using Pydantic
    # --------------------------------------------------------

    response = SupportResponse(
        answer=answer,
        sources=ids,
        confidence=1.0,
    )

    return {
        "answer": response.answer,
        "sources": response.sources,
        "confidence": response.confidence,
        "retrieved_documents": documents,
    }


# ============================================================
# NODE 3 — DIRECT ANSWER
# ============================================================

def direct_answer(state: SupportState):

    answer = (
        "I can only answer questions about Zepto policies right now."
    )

    # --------------------------------------------------------
    # Validate final response using Pydantic
    # --------------------------------------------------------

    response = SupportResponse(
        answer=answer,
        sources=[],
        confidence=1.0,
    )

    return {
        "answer": response.answer,
        "sources": response.sources,
        "confidence": response.confidence,
    }


# ============================================================
# CONDITIONAL ROUTING
# ============================================================

def route_question(state: SupportState):

    if state["intent"] == "policy_question":
        return "retrieve_and_answer"

    return "direct_answer"


# ============================================================
# BUILD LANGGRAPH
# ============================================================

graph_builder = StateGraph(SupportState)


# ------------------------------------------------------------
# Add nodes
# ------------------------------------------------------------

graph_builder.add_node(
    "classify_intent",
    classify_intent
)

graph_builder.add_node(
    "retrieve_and_answer",
    retrieve_and_answer
)

graph_builder.add_node(
    "direct_answer",
    direct_answer
)


# ------------------------------------------------------------
# START → classify_intent
# ------------------------------------------------------------

graph_builder.add_edge(
    START,
    "classify_intent"
)


# ------------------------------------------------------------
# Conditional routing
# ------------------------------------------------------------

graph_builder.add_conditional_edges(
    "classify_intent",
    route_question,
    {
        "retrieve_and_answer": "retrieve_and_answer",
        "direct_answer": "direct_answer",
    },
)


# ------------------------------------------------------------
# End edges
# ------------------------------------------------------------

graph_builder.add_edge(
    "retrieve_and_answer",
    END
)

graph_builder.add_edge(
    "direct_answer",
    END
)


# ------------------------------------------------------------
# Compile graph
# ------------------------------------------------------------

graph = graph_builder.compile()


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    print("\n" + "=" * 60)
    print("TASK 3 + TASK 4 - LANGGRAPH TEST")
    print("=" * 60)

    # ========================================================
    # POLICY QUESTION
    # ========================================================

    policy_result = graph.invoke({
        "query": "What is the delivery fee?"
    })

    print("\nPOLICY QUESTION RESULT")
    print("-" * 60)

    print("Intent:", policy_result["intent"])
    print("Answer:", policy_result["answer"])
    print("Sources:", policy_result["sources"])
    print("Confidence:", policy_result["confidence"])

    # ========================================================
    # GENERAL QUESTION
    # ========================================================

    general_result = graph.invoke({
        "query": "What is the capital of India?"
    })

    print("\nGENERAL QUESTION RESULT")
    print("-" * 60)

    print("Intent:", general_result["intent"])
    print("Answer:", general_result["answer"])
    print("Sources:", general_result["sources"])
    print("Confidence:", general_result["confidence"])

    print("\n" + "=" * 60)
    print("TASK 3 + TASK 4 TEST COMPLETED")
    print("=" * 60)