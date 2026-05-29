import chromadb
from chromadb.utils import embedding_functions

def initialize_vector_collection():
    """Sets up an in-memory ChromaDB vector workspace using local ML models."""
    chroma_client = chromadb.Client()
    # Free local model to compute spatial sentence dimensions
    embed_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )
    collection = chroma_client.get_or_create_collection(
        name="modular_rag_storage", embedding_function=embed_fn
    )
    return collection