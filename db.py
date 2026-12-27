from pathlib import Path
import chromadb
from chromadb.utils import embedding_functions
BASE_DIR = Path(__file__).resolve().parent
client = chromadb.PersistentClient(path=str(BASE_DIR / "chroma_db"))

embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
collection = client.get_or_create_collection(name="support_policies",embedding_function=embedding_fn)