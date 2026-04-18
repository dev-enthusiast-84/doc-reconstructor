export default function ReviewPanel({ doc }) {
  if (!doc) return <div>No content</div>;

  return (
    <div>
      {doc.sections?.map((s, i) => (
        <div key={i} style={{ marginBottom: 20 }}>
          <h3>{s.heading}</h3>
          <p>{s.text}</p>
        </div>
      ))}
    </div>
  );
}