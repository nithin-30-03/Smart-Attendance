---
description: Test backend server and API endpoints
---

# Backend Testing Workflow

Follow these steps to test the backend server and API endpoints.

## Prerequisites
- Python 3.8+ installed
- Virtual environment created (run setup.ps1 if not done)

## Steps

### 1. Navigate to backend directory
```bash
cd backend
```

### 2. Activate virtual environment
```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Start the backend server
// turbo
```bash
python app.py
```

Expected output:
```
==================================================
🎯 Smart Attendance Backend Server
==================================================
Server running on: http://localhost:5000
API Documentation: http://localhost:5000
Health Check: http://localhost:5000/api/health
==================================================
```

### 4. Test API Health Endpoint (in new terminal)
// turbo
```bash
curl http://localhost:5000/api/health
```

Expected response:
```json
{
  "status": "healthy",
  "message": "Smart Attendance API is running"
}
```

### 5. Test Root Endpoint
// turbo
```bash
curl http://localhost:5000
```

Expected response:
```json
{
  "name": "Smart Attendance API",
  "version": "1.0.0",
  "endpoints": {
    "students": "/api/students",
    "attendance": "/api/attendance",
    "statistics": "/api/statistics",
    "health": "/api/health"
  }
}
```

### 6. Test Get All Students
// turbo
```bash
curl http://localhost:5000/api/students
```

Expected: Empty array `[]` or list of students if any exist

### 7. Test Statistics Endpoint
// turbo
```bash
curl http://localhost:5000/api/statistics
```

Expected: Statistics object with counts

## Troubleshooting

**Port 5000 already in use:**
- Stop other services using port 5000
- Or change port in `backend/app.py` (line 81)

**Module not found errors:**
- Ensure virtual environment is activated
- Run `pip install -r requirements.txt`

**Face recognition errors:**
- Backend will work without face_recognition library
- Install Visual Studio Build Tools for full functionality
