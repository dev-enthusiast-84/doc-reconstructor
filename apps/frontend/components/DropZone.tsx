import { useDropzone } from "react-dropzone";

export default function DropZone({ onUpload }) {
  const { getRootProps, getInputProps } = useDropzone({
    onDrop: onUpload
  });

  return (
    <div {...getRootProps()} style={{ border: "2px dashed gray", padding: 20 }}>
      <input {...getInputProps()} />
      Drag files here
    </div>
  );
}