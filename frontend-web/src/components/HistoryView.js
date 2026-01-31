import React, { useState } from 'react';
import { getDatasetDetail } from '../services/api';

function HistoryView({ datasets, onSelectDataset, onRefresh }) {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleViewDataset = async (id) => {
    setLoading(true);
    setError('');
    
    try {
      const response = await getDatasetDetail(id);
      console.log('Dataset loaded:', response.data); // Debug log
      onSelectDataset(response.data);
    } catch (error) {
      console.error('Error loading dataset:', error);
      setError('Failed to load dataset. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="history-view">
      <div className="history-header">
        <div>
          <h2>Upload History</h2>
          <p className="subtitle">Last 5 uploads (automatically managed)</p>
        </div>
        <button onClick={onRefresh} className="btn-secondary">
          🔄 Refresh
        </button>
      </div>

      {error && <div className="error-message">{error}</div>}

      {datasets.length === 0 ? (
        <div className="empty-state">
          <p>No uploads yet. Upload your first CSV file!</p>
        </div>
      ) : (
        <div className="history-list">
          {datasets.map((dataset) => (
            <div key={dataset.id} className="history-card">
              <div className="history-info">
                <h3>{dataset.filename}</h3>
                <p>Uploaded: {new Date(dataset.uploaded_at).toLocaleString()}</p>
                <p>By: {dataset.uploaded_by_username}</p>
                <div className="stats-mini">
                  <span>📊 {dataset.total_equipment} items</span>
                  <span>💨 Avg Flow: {dataset.avg_flowrate.toFixed(2)}</span>
                  <span>🔧 Avg Pressure: {dataset.avg_pressure.toFixed(2)}</span>
                  <span>🌡️ Avg Temp: {dataset.avg_temperature.toFixed(2)}</span>
                </div>
              </div>
              <button 
                onClick={() => handleViewDataset(dataset.id)}
                className="btn-secondary"
                disabled={loading}
              >
                {loading ? '⏳ Loading...' : 'View Details'}
              </button>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default HistoryView;