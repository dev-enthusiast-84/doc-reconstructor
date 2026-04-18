export default function DiffViewer({ diff }) {
  return (
    <pre style={{ background: "#111", color: "#0f0", padding: 10 }}>
      {diff}
    </pre>
  );
}