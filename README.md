# 🧪 Chemical Equipment Visualizer

A full-stack application for visualizing and analyzing chemical equipment data with web and desktop interfaces.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Django](https://img.shields.io/badge/Django-5.0-green.svg)
![React](https://img.shields.io/badge/React-18.2-61DAFB.svg)
![PyQt5](https://img.shields.io/badge/PyQt5-5.15-41CD52.svg)

## Overview

The Chemical Equipment Visualizer is a comprehensive data management and visualization platform designed for chemical engineering professionals. It allows users to upload, analyze, and visualize equipment parameters including flowrate, pressure, and temperature data.

**Key Capabilities:**
- Upload CSV files with equipment data
- Automatic statistical analysis
- Interactive data visualizations (4 chart types)
- PDF report generation
- History management (last 5 uploads)
- Dual interface: Web + Desktop

---

## Features

### 1. Authentication
- User registration and login
- Token-based authentication
- Secure password storage

### 2. Data Management
- CSV file upload with validation
- Automatic data parsing
- Equipment type categorization
- Statistical calculations

### 3. Visualizations
- **Pie Chart:** Equipment type distribution
- **Bar Chart:** Parameter comparison
- **Line Chart:** Flowrate trends
- **Scatter Plot:** Temperature vs Pressure

### 4. Reporting
- PDF report generation
- Summary statistics
- Complete data tables

### 5. History
- Last 5 uploads stored
- One-click dataset switching
- Full details view

---

## Technology Stack

### 1. Backend
- Django 5.0 + Django REST Framework
- Token Authentication
- Pandas for data processing
- ReportLab for PDF generation

### 2. Frontend - Web
- React 18
- Axios for API calls
- Chart.js for visualizations
- React Router for navigation

### 3. Frontend - Desktop
- PyQt5 for GUI
- Matplotlib for charts
- Requests for API communication

---

## Quick Start

### 1. Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Backend runs at: `http://localhost:8000`

### 2. Web Frontend Setup

```bash
cd frontend-web
npm install
npm start
```

Web app runs at: `http://localhost:3000`

### 3. Desktop App Setup

```bash
cd frontend-desktop
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
python main.py
```

---

## Usage

### CSV Format Required

```csv
Equipment Name,Type,Flowrate,Pressure,Temperature
Pump A1,Pump,150.5,45.2,65.0
Valve B2,Valve,200.0,50.1,70.5
Reactor C3,Reactor,180.3,55.8,80.2
```

### Steps to Use

1. **Register/Login** - Create account or login
2. **Upload CSV** - Choose file and upload
3. **View Data** - See statistics and table
4. **Analyze** - View 4 different charts
5. **Export** - Generate PDF report
6. **History** - Access past uploads

---

## API Endpoints

### 1. Authentication
- `POST /api/auth/register/` - Create account
- `POST /api/auth/login/` - Get token
- `POST /api/auth/logout/` - Logout

### 2. Datasets
- `POST /api/datasets/upload/` - Upload CSV
- `GET /api/datasets/` - List uploads
- `GET /api/datasets/{id}/` - Get details
- `GET /api/datasets/{id}/generate_pdf/` - Download PDF

---

## 📸 Screenshots

### 1. Web Application
<p align="center">
  <img src="./assets/web-login.png" width="30%" />
  <img src="./assets/web-dashboard.png" width="30%" />
  <img src="./assets/web-datatable.png" width="30%" />
  <img src="./assets/web-pdf_download.png" width="30%" />
  <img src="./assets/web-chart(pie).png" width="30%" />
  <img src="./assets/web-history.png" width="30%" />
</p>

### 2. Desktop Application
<p align="center">
  <img src="./assets/desktop-dashboard.png" width="45%" />
  <img src="./assets/desktop-datatable.png" width="45%" />
  <img src="./assets/desktop-pdf_download.png" width="30%" />
  <img src="./assets/desktop-charts.png" width="30%" />
  <img src="./assets/desktop-history.png" width="30%" />
</p>

---

## 🎬 Demo Video

**Link:** https://drive.google.com/file/d/18iHDl2yreZOPwbl6GvvaOiRUUVNP3c0D/view?usp=sharing

**Contents:**
1. Login/Registration demonstration
2. CSV upload process
3. Data table view
4. Charts visualization
5. PDF export
6. History browsing and dataset switching

---

## Project Structure

```
chemical-equipment-visualizer/
├── assests/                  # Screenshots of Web & Desktop App
├── backend/                  # Django REST API
│   ├── api/                  # API application
│   │   ├── models.py         # Database models
│   │   ├── views.py          # API endpoints
│   │   ├── serializers.py    # Data serializers
│   │   └── urls.py           # API routes
│   ├── config/               # Django settings
│   └── requirements.txt      # Python dependencies
├── frontend-web/             # React application
│   ├── src/
│   │   ├── components/       # React components
│   │   ├── services/         # API integration
│   │   └── styles/           # CSS styling
│   └── package.json          # Node dependencies
├── frontend-desktop/         # PyQt5 application
│   ├── main.py               # Main application
│   └── requirements.txt      # Python dependencies
└── README.md                 # This file
```

---

## Author

**Aloukik Das**
- GitHub: @aloukikdas
- Email: aloukikdas6@gmail.com

---

## Repository

**GitHub:** https://github.com/aloukikdas/chemical-equipment-visualizer

---

## License

Distributed under the MIT License. See LICENSE for more information.

---

## 🔗 Important Links

- **Backend API:** http://localhost:8000/api/
- **Web App:** http://localhost:3000
- **Demo Video:** https://drive.google.com/file/d/18iHDl2yreZOPwbl6GvvaOiRUUVNP3c0D/view?usp=sharing
- **Repository:** https://github.com/aloukikdas/chemical-equipment-visualizer

---

**Built for Chemical Equipment Visualization**
