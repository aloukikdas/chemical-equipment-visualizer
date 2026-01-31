import axios from 'axios';

const API_URL = 'http://localhost:8000/api';

const api = axios.create({
    baseURL: API_URL,
});

// Add a helper to attach the Token to every request if it exists
api.interceptors.request.use((config) => {
    const token = localStorage.getItem('token');
    if (token) {
        config.headers.Authorization = `Token ${token}`;
    }
    return config;
});

// These match exactly what Dashboard.js is looking for:
export const login = (credentials) => api.post('/auth/login/', credentials);
export const register = (userData) => api.post('/auth/register/', userData);
export const logout = () => api.post('/logout/');
export const getCurrentUser = () => api.get('/user/');

// CSV and Data functions
export const uploadDataset = (file) => {
    const formData = new FormData();
    formData.append('file', file);
    return api.post('/datasets/upload/', formData); 
};
export const getDatasets = () => api.get('/datasets/');
export const getDatasetDetail = (id) => api.get(`/datasets/${id}/`);
export const generatePDF = (id) => api.get(`/datasets/${id}/generate_pdf/`, { responseType: 'blob' });

export default api;