import "./ImageUpload.scss";
import { useState, useEffect, useRef } from "react";

const MAX_FILE_SIZE = 5 * 1024 * 1024;
const ALLOWED_FILE_TYPES = ["image/jpeg", "image/png", "image/webp"];
const API_URL = import.meta.env.VITE_API_URL;

function ImageUpload() {
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [previewUrl, setPreviewUrl] = useState<string | null>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);

  useEffect(() => {
    return () => {
      if (previewUrl) {
        URL.revokeObjectURL(previewUrl);
      }
    };
  }, [previewUrl]);

  const handleFileChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0] ?? null;

    setError(null);
    setPreviewUrl(null);

    if (!file) {
      setSelectedFile(null);
      return;
    }

    if (!ALLOWED_FILE_TYPES.includes(file.type)) {
      setError("Only JPEG, PNG and WebP images are supported.");
      setSelectedFile(null);
      event.target.value = "";
      return;
    }

    if (file.size > MAX_FILE_SIZE) {
      setError("Image must not exceed 5 MiB.");
      setSelectedFile(null);
      event.target.value = "";
      return;
    }

    if (file.size === 0) {
      setError("Image file is empty.");
      setSelectedFile(null);
      event.target.value = "";
      return;
    }

    setSelectedFile(file);
    setPreviewUrl(URL.createObjectURL(file));

    setSelectedFile(file);
  };

  const handleReset = () => {
    setSelectedFile(null);
    setPreviewUrl(null);
    setError(null);

    if (fileInputRef.current) {
      fileInputRef.current.value = "";
    }
  };

  const handleAnalyze = async () => {
    if (!selectedFile || isAnalyzing) {
      return;
    }

    setError(null);
    setIsAnalyzing(true);

    const formData = new FormData();
    formData.append("image", selectedFile);

    try {
      const response = await fetch(`${API_URL}/api/analyze`, {
        method: "POST",
        body: formData,
      });

      const data = await response.json();
      console.log(data);
    } catch (error) {
      setError("Unable to analyze plant. Please try again.");
      console.error(error);
    } finally {
      setIsAnalyzing(false);
    }
  };

  return (
    <section className="hero">
      <h2>Upload Your Plant Image</h2>
      <label htmlFor="plant-image">Choose a plant photo</label>
      <input
        id="plant-image"
        ref={fileInputRef}
        type="file"
        accept="image/jpeg,image/png,image/webp"
        onChange={handleFileChange}
      />
      {selectedFile !== null && <p>{selectedFile.name}</p>}
      {error !== null && (
        <p className="hero__error" role="alert">
          {error}
        </p>
      )}
      {previewUrl !== null && (
        <img
          className="hero__preview"
          src={previewUrl}
          alt="Selected plant for analysis"
        />
      )}
      <button
        type="button"
        disabled={isAnalyzing || !selectedFile}
        onClick={handleAnalyze}
      >
        Analyze Plant
      </button>
      {selectedFile !== null && (
        <button type="button" onClick={handleReset}>
          Remove Image
        </button>
      )}
    </section>
  );
}

export default ImageUpload;
