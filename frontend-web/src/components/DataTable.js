import React, { useState } from 'react';
import { generatePDF } from '../services/api';

function DataTable({ dataset }) {
  const [downloading, setDownloading] = useState(false);
  const [error, setError] = useState('');

  const handleDownloadPDF = async () => {
    setDownloading(true);
    setError('');
    
    try {
      const response = await generatePDF(dataset.id);
      
      // Create a blob from the response
      const blob = new Blob([response.data], { type: 'application/pdf' });
      const url = window.URL.createObjectURL(blob);
      
      // Create a temporary link and trigger download
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `${dataset.filename}_report.pdf`);
      document.body.appendChild(link);
      link.click();
      
      // Cleanup
      link.remove();
      window.URL.revokeObjectURL(url);
    } catch (error) {
      console.error('Error downloading PDF:', error);
      setError('Failed to generate PDF. Please try again.');
    } finally {
      setDownloading(false);
    }
  };

  return (
    <div className="data-table">
      <div className="table-header">
        <h2>Equipment Data</h2>
        <button 
          onClick={handleDownloadPDF} 
          className="btn-secondary"
          disabled={downloading}
        >
          {downloading ? '⏳ Generating...' : '📄 Download PDF Report'}
        </button>
      </div>

      {error && <div className="error-message">{error}</div>}

      <div className="summary-stats">
        <div className="stat-card">
          <h3>Total Equipment</h3>
          <p>{dataset.total_equipment}</p>
        </div>
        <div className="stat-card">
          <h3>Avg Flowrate</h3>
          <p>{dataset.avg_flowrate.toFixed(2)}</p>
        </div>
        <div className="stat-card">
          <h3>Avg Pressure</h3>
          <p>{dataset.avg_pressure.toFixed(2)}</p>
        </div>
        <div className="stat-card">
          <h3>Avg Temperature</h3>
          <p>{dataset.avg_temperature.toFixed(2)}</p>
        </div>
      </div>

      <div className="table-container">
        <table>
          <thead>
            <tr>
              <th>Equipment Name</th>
              <th>Type</th>
              <th>Flowrate</th>
              <th>Pressure</th>
              <th>Temperature</th>
            </tr>
          </thead>
          <tbody>
            {dataset.equipment && dataset.equipment.map((item) => (
              <tr key={item.id}>
                <td>{item.name}</td>
                <td>{item.equipment_type}</td>
                <td>{item.flowrate.toFixed(2)}</td>
                <td>{item.pressure.toFixed(2)}</td>
                <td>{item.temperature.toFixed(2)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default DataTable;