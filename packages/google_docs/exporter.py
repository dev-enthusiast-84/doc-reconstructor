# Google Docs exporter modulefrom googleapiclient.discovery import build
from google.oauth2 import service_account
import os

SCOPES = ["https://www.googleapis.com/auth/documents"]

def export_doc(doc):
    creds_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

    creds = service_account.Credentials.from_service_account_file(
        creds_path, scopes=SCOPES
    )

    service = build("docs", "v1", credentials=creds)

    document = service.documents().create(
        body={"title": "Reconstructed Doc"}
    ).execute()

    doc_id = document["documentId"]

    requests = []
    index = 1

    for s in doc.get("sections", []):
        text = f"{s.get('heading','')}\n{s.get('text','')}\n\n"

        requests.append({
            "insertText": {
                "location": {"index": index},
                "text": text
            }
        })

        index += len(text)

    service.documents().batchUpdate(
        documentId=doc_id,
        body={"requests": requests}
    ).execute()

    return f"https://docs.google.com/document/d/{doc_id}/edit"