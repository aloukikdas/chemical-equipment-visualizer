import React from 'react';
import { Bar, Line, Pie } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  LineElement,
  PointElement,
  ArcElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  LineElement,
  PointElement,
  ArcElement,
  Title,
  Tooltip,
  Legend
);

function ChartView({ dataset }) {
  // Equipment type distribution
  const typeCount = {};
  dataset.equipment.forEach(item => {
    typeCount[item.equipment_type] = (typeCount[item.equipment_type] || 0) + 1;
  });

  const pieData = {
    labels: Object.keys(typeCount),
    datasets: [{
      label: 'Equipment Distribution',
      data: Object.values(typeCount),
      backgroundColor: [
        'rgba(255, 99, 132, 0.6)',
        'rgba(54, 162, 235, 0.6)',
        'rgba(255, 206, 86, 0.6)',
        'rgba(75, 192, 192, 0.6)',
        'rgba(153, 102, 255, 0.6)',
      ],
    }],
  };

  // Parameter comparison
  const barData = {
    labels: dataset.equipment.map(item => item.name),
    datasets: [
      {
        label: 'Flowrate',
        data: dataset.equipment.map(item => item.flowrate),
        backgroundColor: 'rgba(75, 192, 192, 0.6)',
      },
      {
        label: 'Pressure',
        data: dataset.equipment.map(item => item.pressure),
        backgroundColor: 'rgba(255, 99, 132, 0.6)',
      },
      {
        label: 'Temperature',
        data: dataset.equipment.map(item => item.temperature),
        backgroundColor: 'rgba(255, 206, 86, 0.6)',
      },
    ],
  };

  const lineData = {
    labels: dataset.equipment.map(item => item.name),
    datasets: [
      {
        label: 'Flowrate',
        data: dataset.equipment.map(item => item.flowrate),
        borderColor: 'rgb(75, 192, 192)',
        tension: 0.1,
      },
      {
        label: 'Pressure',
        data: dataset.equipment.map(item => item.pressure),
        borderColor: 'rgb(255, 99, 132)',
        tension: 0.1,
      },
      {
        label: 'Temperature',
        data: dataset.equipment.map(item => item.temperature),
        borderColor: 'rgb(255, 206, 86)',
        tension: 0.1,
      },
    ],
  };

  return (
    <div className="chart-view">
      <h2>Data Visualization</h2>
      
      <div className="charts-grid">
        <div className="chart-container">
          <h3>Equipment Type Distribution</h3>
          <Pie data={pieData} />
        </div>

        <div className="chart-container chart-wide">
          <h3>Parameter Comparison (Bar Chart)</h3>
          <Bar data={barData} />
        </div>

        <div className="chart-container chart-wide">
          <h3>Parameter Trends (Line Chart)</h3>
          <Line data={lineData} />
        </div>
      </div>
    </div>
  );
}

export default ChartView;