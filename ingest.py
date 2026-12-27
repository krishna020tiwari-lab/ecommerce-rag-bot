from pathlib import Path
from db import collection

BASE_DIR = Path(__file__).resolve().parent
text = (BASE_DIR / "data" / "policies.md").read_text(encoding="utf-8")
sections = [s.strip() for s in text.split("# ") if s.strip()]

ids = [f"doc_{i}" for i in range(len(sections))]

collection.upsert(ids=ids, documents=sections)
print(f"Indexed {collection.count()} sections.")