import { useState } from "react";
import DropZone from "../components/DropZone";

export default function Home() {
  const [doc, setDoc] = useState(null);
  const API = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000";

  const upload = async (files) => {
    const formData = new FormData();
    files.forEach(f => formData.append("files", f));

    const res = await fetch(`${API}/upload/`, {
      method: "POST",
      body: formData
    });

    const data = await res.json();
    setDoc(data);
  };

  return (
    <div>
      <DropZone onUpload={upload} />
      <pre>{JSON.stringify(doc, null, 2)}</pre>
    </div>
  );
}