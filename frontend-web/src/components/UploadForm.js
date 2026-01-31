import React, { useState } from 'react';
import { uploadDataset } from '../services/api';

function UploadForm({ onUploadSuccess }) {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile) {
      if (!selectedFile.name.endsWith('.csv')) {
        setError('Please select a CSV file');
        setFile(null);
        return;
      }
      setFile(selectedFile);
      setError('');
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!file) {
      setError('Please select a file');
      return;
    }

    setLoading(true);
    setError('');
    setSuccess('');

    try {
      const response = await uploadDataset(file);
      setSuccess(`Successfully uploaded ${file.name}!`);
      onUploadSuccess(response.data);
      setFile(null);
      // Reset file input
      e.target.reset();
    } catch (err) {
      setError(err.response?.data?.error || 'Upload failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="upload-form">
      <h2>Upload CSV File</h2>
      <p className="instruction">
        Upload a CSV file with columns: Equipment Name, Type, Flowrate, Pressure, Temperature
      </p>

      {error && <div className="error-message">{error}</div>}
      {success && <div className="success-message">{success}</div>}

      <form onSubmit={handleSubmit}>
        <div className="file-input-container">
          <input
            type="file"
            accept=".csv"
            onChange={handleFileChange}
            id="file-upload"
          />
          <label htmlFor="file-upload" className="file-label">
            {file ? file.name : 'Choose CSV file...'}
          </label>
        </div>

        <button type="submit" className="btn-primary" disabled={loading || !file}>
          {loading ? 'Uploading...' : 'Upload'}
        </button>
      </form>

      <div className="csv-format">
        <h3>Expected CSV Format:</h3>
        <pre>
Equipment Name,Type,Flowrate,Pressure,Temperature
Pump A1,Pump,150.5,45.2,65.0
Valve B2,Valve,200.0,50.1,70.5
        </pre>
      </div>
    </div>
  );
}

export default UploadForm;