# Smart Attendance System - Complete Setup Guide

## 🚀 Quick Start

### Option 1: Client-Side Only (No Backend)
Simply open `index.html` in your browser. Uses localStorage for data storage.

### Option 2: Full Stack with Backend (Recommended)
Get real face recognition with Flask backend!

## 📦 Backend Setup

### Step 1: Install Python Dependencies

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

**Note**: Installing `face_recognition` may take a few minutes as it includes dlib.

### Step 2: Start the Backend Server

```bash
python app.py
```

You should see:
```
🎯 Smart Attendance Backend Server
Server running on: http://localhost:5000
```

## 🌐 Frontend Setup

### Step 1: Serve Frontend Files

Open a new terminal and navigate to the project root:

```bash
# On Windows (PowerShell):
python -m http.server 8000

# On Mac/Linux:
python3 -m http.server 8000
```

### Step 2: Open in Browser

Navigate to: `http://localhost:8000`

The frontend will automatically detect if the backend is running and use it for face recognition!

## 📁 Project Structure

```
smart/
├── index.html              # Landing page
├── register.html           # Student registration
├── attendance.html         # Attendance marking
├── students.html           # Student viewer
├── records.html            # Attendance records
├── style.css               # Design system
├── app.js                  # Main app logic
├── storage.js              # LocalStorage fallback
├── config.js               # API configuration
├── README.md               # This file
│
└── backend/                # Flask backend
    ├── app.py              # Main Flask app
    ├── config.py           # Configuration
    ├── models.py           # Database models
    ├── requirements.txt    # Python dependencies
    ├── routes/             # API routes
    │   ├── students.py
    │   ├── attendance.py
    │   └── statistics.py
    ├── services/           # Business logic
    │   └── face_recognition_service.py
    └── data/               # Data storage (auto-created)
        ├── database.db     # SQLite database
        ├── photos/         # Student photos
        └── faces/          # Face encodings
```

## 🎯 Features

### With Backend (Full Stack)
- ✅ **Real Face Recognition** using dlib's ResNet model
- ✅ **SQLite Database** for persistent storage
- ✅ **RESTful API** for all operations
- ✅ **Automatic duplicate prevention**
- ✅ **Advanced statistics**

### Without Backend (Client-Side)
- ✅ **Camera integration** for photo capture
- ✅ **LocalStorage** for data persistence
- ✅ **Simulated recognition** (random selection)
- ✅ **All UI features** work normally

## 🔧 Usage

### 1. Register a Student

1. Go to **Register** page
2. Fill in student details
3. Click "Start Camera"
4. Click "Start Capture" to collect 50 samples
5. Click "Register Student"

**With Backend**: Face encodings are generated and stored in database
**Without Backend**: Images are stored in localStorage

### 2. Mark Attendance

1. Go to **Attendance** page
2. Click "Start Recognition"
3. Face the camera

**With Backend**: Real face recognition compares against all registered students
**Without Backend**: Randomly selects a registered student for demo

### 3. View Students

Browse all registered students with search and filter capabilities.

### 4. View Records

See attendance records with statistics and export to CSV.

## 🐛 Troubleshooting

### Backend Installation Issues

**Problem**: CMake error when installing face_recognition
```bash
# Solution: Install CMake first
pip install cmake
pip install dlib
pip install face-recognition
```

**Problem**: Visual Studio Build Tools required (Windows)
```
# Solution: Install Visual Studio Build Tools
# Or use pre-built wheel:
pip install dlib-binary
```

**Problem**: Port 5000 already in use
```bash
# Solution: Change port in backend/app.py
app.run(debug=True, host='0.0.0.0', port=5001)  # Use different port
```

### Frontend Issues

**Problem**: CORS errors
```
# Solution: Backend has CORS enabled for localhost:8000
# Make sure you're accessing via http://localhost:8000, not file://
```

**Problem**: Camera not working
```
# Solution: 
# 1. Use HTTPS or localhost (required for camera access)
# 2. Grant camera permissions when prompted
# 3. Check browser console for errors
```

## 📊 API Documentation

### Register Student
```bash
POST http://localhost:5000/api/students
Content-Type: application/json

{
  "student_id": "STU001",
  "name": "John Doe",
  "email": "john@example.com",
  "department": "Computer Science",
  "year": "3",
  "phone": "+1234567890",
  "photo": "base64_image_data",
  "samples": ["base64_sample1", "base64_sample2", ...]
}
```

### Mark Attendance
```bash
POST http://localhost:5000/api/attendance/mark
Content-Type: application/json

{
  "image": "base64_image_data"
}
```

### Get All Students
```bash
GET http://localhost:5000/api/students
```

### Get Statistics
```bash
GET http://localhost:5000/api/statistics
```

## 🔐 Security Notes

**For Production**:
- Change SECRET_KEY in config.py
- Use HTTPS
- Add authentication (JWT)
- Implement rate limiting
- Validate all inputs
- Use environment variables for secrets

## 📝 License

MIT License

## 🤝 Contributing

Feel free to submit issues and pull requests!

---

**Made with ❤️ using Flask, OpenCV, and modern web technologies**
