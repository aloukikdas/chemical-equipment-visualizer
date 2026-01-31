import React, { useState, useEffect } from 'react';
import { getDatasets } from '../services/api';
import UploadForm from './UploadForm';
import DataTable from './DataTable';
import ChartView from './ChartView';
import HistoryView from './HistoryView';
import '../styles/Dashboard.css';

function Dashboard({ onLogout }) {
  const [activeTab, setActiveTab] = useState('upload');
  const [currentDataset, setCurrentDataset] = useState(null);
  const [datasets, setDatasets] = useState([]);

  const [username, setUsername] = useState('User');

  useEffect(() => {
    const storedUser = localStorage.getItem('username');
    if (storedUser) {
      setUsername(storedUser);
    }
    loadDatasets();
  }, []);

 

  const loadDatasets = async () => {
    try {
      const response = await getDatasets();
      setDatasets(response.data);
    } catch (error) {
      console.error('Error loading datasets:', error);
    }
  };

  const handleUploadSuccess = (dataset) => {
    setCurrentDataset(dataset);
    loadDatasets();
    setActiveTab('table');
  };

  const handleLogout = async () => {
    localStorage.removeItem('token');
    localStorage.removeItem('username');
    window.location.href = '/login';
  };

  return (
    <div className="dashboard">
      <header className="dashboard-header">
        <h1>🧪 Chemical Equipment Visualizer</h1>
        <div className="user-info">
          <span>Welcome, {username}!</span>
          <button onClick={handleLogout} className="btn-logout">Logout</button>
        </div>
      </header>

      <div className="dashboard-content">
        <nav className="tabs">
          <button 
            className={activeTab === 'upload' ? 'active' : ''} 
            onClick={() => setActiveTab('upload')}
          >
            📤 Upload CSV
          </button>
          <button 
            className={activeTab === 'table' ? 'active' : ''} 
            onClick={() => setActiveTab('table')}
            disabled={!currentDataset}
          >
            📊 Data Table
          </button>
          <button 
            className={activeTab === 'charts' ? 'active' : ''} 
            onClick={() => setActiveTab('charts')}
            disabled={!currentDataset}
          >
            📈 Charts
          </button>
          <button 
            className={activeTab === 'history' ? 'active' : ''} 
            onClick={() => setActiveTab('history')}
          >
            📚 History
          </button>
        </nav>

        <div className="tab-content">
          {activeTab === 'upload' && (
            <UploadForm onUploadSuccess={handleUploadSuccess} />
          )}
          {activeTab === 'table' && currentDataset && (
            <DataTable dataset={currentDataset} />
          )}
          {activeTab === 'charts' && currentDataset && (
            <ChartView dataset={currentDataset} />
          )}
          {activeTab === 'history' && (
            <HistoryView 
              datasets={datasets} 
              onSelectDataset={(dataset) => {
                setCurrentDataset(dataset);
                setActiveTab('table');
              }}
              onRefresh={loadDatasets}
            />
          )}
        </div>
      </div>
    </div>
  );
}

export default Dashboard;