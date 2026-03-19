import { useState } from "react";

function Upload() {
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);

  const handleFileChange = (e) => {
    const selected = e.target.files[0];
    setFile(selected);
    setPreview(URL.createObjectURL(selected));
    setResult("");
  };

  const handleSubmit = async () => {
    if (!file) return;

    const formData = new FormData();
    formData.append("image", file); // FIXED

    setLoading(true);

    const response = await fetch("http://127.0.0.1:5000/predict", { // FIXED
      method: "POST",
      body: formData,
    });

    const data = await response.json();

    setResult(
      `Digit: ${data.digit} | Confidence: ${(data.confidence * 100).toFixed(2)}% | Text: ${data.text}`
    );

    setLoading(false);
  };

  return (
    <div className="card">
      <input type="file" accept="image/*" onChange={handleFileChange} />

      {preview && (
        <img
          src={preview}
          alt="preview"
          style={{ width: "100%", marginTop: "12px", borderRadius: "8px" }}
        />
      )}

      <button onClick={handleSubmit} style={{ marginTop: "12px" }}>
        Run OCR
      </button>

      {loading && <p>Processing...</p>}
      {result && <p className="result">{result}</p>}
    </div>
  );
}

export default Upload;