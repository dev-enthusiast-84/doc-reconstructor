import json
from services.gemini_service import process_pages
from vector_memory.store import store

async def run_pipeline(files):
    pages = []

    for f in files:
        content = await f.read()
        pages.append(content.decode(errors="ignore")[:2000])

    raw = process_pages(pages, store.data)

    parsed = safe_parse(raw)

    for s in parsed.get("sections", []):
        store.add(s.get("text", ""))

    return parsed

    import json

def safe_parse(text):
    try:
        return json.loads(text)
    except:
        return {
            "sections": [
                {"heading": "Fallback", "text": text}
            ]
        }