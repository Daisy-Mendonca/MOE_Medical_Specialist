import React, { useState } from "react";
import axios from "axios";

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
        setResults(response.data);   // ✅ no .predictions
    } catch (error) {
        console.error("Error uploading file", error.response?.data || error.message);
        alert("Prediction failed!");
    }
  };

  return (
    <div className="p-6 bg-gray-100 rounded-lg shadow-md max-w-md mx-auto">
      <h2 className="text-xl font-bold mb-4">Medical Specialist</h2>

      <form onSubmit={handleSubmit} className="space-y-4">
        <input type="file" onChange={handleFileChange} accept="image/*" />

        <select
          value={modality}
          onChange={(e) => setModality(e.target.value)}
          className="border p-2 rounded w-full"
        >
          <option value="chest_xray">Chest X-ray</option>
          <option value="brain_mri">Brain MRI</option>
          <option value="retina">Retina</option>
        </select>

        <button
          type="submit"
          className="w-full bg-blue-600 text-white py-2 px-4 rounded hover:bg-blue-700"
        >
          Analyze
        </button>
      </form>

      {results && (
        <div className="mt-4 bg-white p-3 rounded shadow">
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
