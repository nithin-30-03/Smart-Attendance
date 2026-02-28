// API Configuration
// API Configuration
// Use relative path so it works automatically on localhost:5000 AND production website
const API_BASE_URL = '/api';

// Application Configuration
const CONFIG = {
    SAMPLE_COUNT: 50,           // Number of face samples to capture
    ATTENDANCE_COOLDOWN: 3000,  // 3 seconds cooldown between attendance marks
    DEBUG: true                 // Enable debug logging
};

const API_ENDPOINTS = {
    students: `${API_BASE_URL}/students`,
    studentById: (id) => `${API_BASE_URL}/students/${id}`,
    attendanceMark: `${API_BASE_URL}/attendance/mark`,
    attendance: `${API_BASE_URL}/attendance`,
    attendanceToday: `${API_BASE_URL}/attendance/today`,
    attendanceByStudent: (id) => `${API_BASE_URL}/attendance/student/${id}`,
    statistics: `${API_BASE_URL}/statistics`,
    photo: (studentId) => `${API_BASE_URL}/photos/${studentId}.jpg`,
    login: `${API_BASE_URL}/auth/login`,
    logout: `${API_BASE_URL}/auth/logout`
};

// API Helper Functions with Error Handling
async function apiRequest(url, options = {}) {
    try {
        const response = await fetch(url, {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            ...options
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        return data;
    } catch (error) {
        console.error('API Request Error:', error);
        throw error;
    }
}

// Check if backend is available
async function checkBackendAvailable() {
    try {
        const response = await fetch(`${API_BASE_URL}/health`, { timeout: 3000 });
        return response.ok;
    } catch {
        return false;
    }
}

// Use backend if available, otherwise fallback to localStorage
let USE_BACKEND = false;

// Check backend availability on load
checkBackendAvailable().then(available => {
    USE_BACKEND = available;
    const statusEl = document.getElementById('connectionStatus');

    if (USE_BACKEND) {
        console.log('✅ Backend API connected');
        if (typeof showNotification === 'function') {
            showNotification('Connected to backend server', 'success', 2000);
        }
        if (statusEl) {
            statusEl.innerHTML = '<span class="status-indicator connected"></span> Connected to Server';
        }
    } else {
        console.log('⚠️ Backend not available, using localStorage');
        if (typeof showNotification === 'function') {
            showNotification('Using offline mode (localStorage)', 'warning', 3000);
        }
        if (statusEl) {
            statusEl.innerHTML = '<span class="status-indicator disconnected"></span> Offline Mode (LocalStorage)';
        }
    }
});

// Utility: Validate email format
function isValidEmail(email) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
}

// Utility: Validate phone format
function isValidPhone(phone) {
    return /^\+?[\d\s-]{10,}$/.test(phone) || phone === '';
}

// Utility: Validate student ID format
function isValidStudentId(id) {
    return /^[A-Za-z0-9]{3,20}$/.test(id);
}
