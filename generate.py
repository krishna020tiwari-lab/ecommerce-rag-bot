import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from retrieve import retrieve

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])


def generate_answer(user_query: str, k: int = 3) -> tuple[str, list[str]]:
    chunks = retrieve(user_query, k=k)
    context = "\n\n---\n\n".join(chunks)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"Context:\n{context}\n\nQuestion: {user_query}",
        config=types.GenerateContentConfig(
            system_instruction=(
                "You are a helpful e-commerce customer support assistant. "
                "Always reply in English. "
                "Answer the customer's question using ONLY the policy context provided. "
                "Do not invent fees, rules, or details that are not in the context. "
                "If the answer is not in the context, say: I don't have that information."
            ),
            temperature=0.0,
        ),
    )

    return response.text, chunks