from pathlib import Path
from db import collection


def ingest():
    BASE_DIR = Path(__file__).resolve().parent
    text = (BASE_DIR / "data" / "policies.md").read_text(encoding="utf-8")
    sections = [s.strip() for s in text.split("# ") if s.strip()]
    ids = [f"doc_{i}" for i in range(len(sections))]
    existing_ids = set(collection.get()["ids"])
    stale_ids = list(existing_ids - set(ids))
    if stale_ids:
        collection.delete(ids=stale_ids)
        collection.upsert(ids=ids, documents=sections)
    print(f"Indexed {collection.count()} sections.")

if __name__ == "__main__":
    ingest()