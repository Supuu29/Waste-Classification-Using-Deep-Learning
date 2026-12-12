
import { useState, useEffect } from "react";
import { predictWaste, getPredictionHistory } from "./api";
import Analytics from "./Analytics";
import "./App.css";

function App() {
  const [image, setImage] = useState(null);
  const [preview, setPreview] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [history, setHistory] = useState([]);
  const [error, setError] = useState("");

  const handleImage = (file) => {
    if (!file) return;

    setError("");
    setResult(null);

    if (!file.type.startsWith("image/")) {
      setError("Please select a valid image file.");
      return;
    }

    if (file.size > 5 * 1024 * 1024) {
      setError("Image size must be less than 5 MB.");
      return;
    }

    setImage(file);
    setPreview(URL.createObjectURL(file));
  };

  const handleDrop = (e) => {
    e.preventDefault();
    handleImage(e.dataTransfer.files[0]);
  };

  const fetchHistory = async () => {
    try {
      const response = await getPredictionHistory();
      setHistory(response.data.history || []);
    } catch (error) {
      console.error("Failed to fetch prediction history:", error);
    }
  };

  useEffect(() => {
    fetchHistory();
  }, []);

  const handlePredict = async () => {
    if (!image) {
      setError("Please upload an image first.");
      return;
    }

    const formData = new FormData();
    formData.append("image", image);

    try {
      setLoading(true);
      setError("");

      const response = await predictWaste(formData);
      setResult(response.data);

      await fetchHistory();
    } catch (error) {
      setError(
        error.response?.data?.error ||
        "Prediction failed. Please check the backend server."
      );
    } finally {
      setLoading(false);
    }
  };

  const handleRemoveImage = () => {
    setImage(null);
    setPreview(null);
    setResult(null);
    setError("");
  };

  return (
    <div className="app">
      <h1>Waste Classification</h1>
      <p>Upload a waste image to predict its category.</p>

      <div
        className="upload-card"
        onDragOver={(e) => e.preventDefault()}
        onDrop={handleDrop}
      >
        <div className="upload-icon">♻️</div>

        <h3>Upload Waste Image</h3>
        <p>Drag and drop your image here</p>
        <p>or</p>

        <label className="upload-label">
          Choose Image
          <input
            type="file"
            accept="image/*"
            hidden
            onChange={(e) => handleImage(e.target.files[0])}
          />
        </label>

        <p>Maximum image size: 5 MB</p>

        {preview && (
          <div className="preview-container">
            <img src={preview} alt="Waste preview" />
            <p>{image.name}</p>
            <button type="button" onClick={handleRemoveImage}>
              Remove Image
            </button>
          </div>
        )}

        {error && (
          <p className="error-message">{error}</p>
        )}

        <button onClick={handlePredict} disabled={loading}>
          {loading ? "Predicting..." : "Predict Waste"}
        </button>

        {result && (
          <div className="result-card">
            <h2>Prediction: {result.prediction}</h2>
            <p>Confidence: {result.confidence}%</p>
          </div>
        )}
      </div>

      <div className="history-section">
        <h2>Prediction History</h2>

        <p>Total Predictions: {history.length}</p>

        <div className="history-table-container">
          <table>
            <thead>
              <tr>
                <th>Image Name</th>
                <th>Prediction</th>
                <th>Confidence</th>
                <th>Date Time</th>
              </tr>
            </thead>

            <tbody>
              {history.length > 0 ? (
                history.map((item, index) => (
                  <tr key={item["Prediction ID"] || index}>
                    <td>{item["Image Name"]}</td>
                    <td>{item.Prediction}</td>
                    <td>{item.Confidence}%</td>
                    <td>{item["Date Time"]}</td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan="4">
                    No prediction history found.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>

      <Analytics />

    </div>
  );
}

export default App;
