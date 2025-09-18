import React, { useState } from "react";
import axios from "axios";
import "./UploadForm.css"

const UploadForm = () => {
  const [file, setFile] = useState(null);
  const [modality, setModality] = useState("chest_xray");
  const [results, setResults] = useState(null);

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!file) {
      alert("Please upload an image");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);
    formData.append("modality", modality);

    try {
        const response = await axios.post("http://127.0.0.1:8000/predict", formData);
        setResults(response.data);   // no .predictions
    } catch (error) {
        console.error("Error uploading file", error.response?.data || error.message);
        alert("Prediction failed!");
    }
  };

  return (
    <div className="uc1">
      <h2 className="uc2">Medical Specialist</h2>

      <form onSubmit={handleSubmit} className="uc3">
        <input type="file" onChange={handleFileChange} accept="image/*" />

        <select
          value={modality}
          onChange={(e) => setModality(e.target.value)}
          className="uc4"
        >
          <option value="chest_xray">Chest X-ray</option>
          <option value="brain_mri">Brain MRI</option>
          <option value="retina">Retina</option>
        </select>

        <button
          type="submit"
          className="uc5"
        >
          Analyze
        </button>
      </form>

      {results && (
        <div className="uc6">
          <h3 className="font-semibold">Results:</h3>
          <ul>
            {Object.entries(results.predictions || {})
            .filter(([disease, _]) => disease)
            .map(([disease, score]) => (
            <li key={disease}>
              {disease}: {(score * 100).toFixed(2)}%
            </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};

export default UploadForm;
