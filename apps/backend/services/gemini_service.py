import google.generativeai as genai
import json
from core.config import settings

genai.configure(api_key=settings.GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-1.5-pro")

def process_pages(pages, memory):
    prompt = f"""
Return STRICT JSON ONLY.

Reconstruct document with formatting.

MEMORY:
{memory}

PAGES:
{pages}

Format:
{{
  "sections": [
    {{
      "heading": "string",
      "text": "string"
    }}
  ]
}}
"""

    response = model.generate_content(prompt)

    text = response.text.strip()

    # 🧠 HARD JSON CLEANUP (critical)
    if text.startswith("```"):
        text = text.split("```")[1]

    try:
        return json.dumps(json.loads(text))
    except:
        return json.dumps({
            "sections": [
                {"heading": "Recovered", "text": text}
            ]
        })