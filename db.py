import os
from pathlib import Path
from dotenv import load_dotenv
import chromadb
from chromadb import Documents, EmbeddingFunction, Embeddings
from google import genai

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
genai_client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])


class GeminiEmbeddingFunction(EmbeddingFunction):
    def __call__(self, input: Documents) -> Embeddings:
        response = genai_client.models.embed_content(
            model="gemini-embedding-001",
            contents=input,
        )
        return [e.values for e in response.embeddings]


client = chromadb.PersistentClient(path=str(BASE_DIR / "chroma_db"))
embedding_fn = GeminiEmbeddingFunction()
collection = client.get_or_create_collection(
    name="support_policies",
    embedding_function=embedding_fn,
)