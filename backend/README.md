# Smart Attendance Backend

Flask backend with real face recognition using OpenCV and face_recognition library.

## Quick Start

### 1. Install Dependencies

```bash
cd backend
python -m venv venv

# On Windows
venv\Scripts\activate

# On Mac/Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 2. Run the Server

```bash
python app.py
```

Server will start on `http://localhost:5000`

### 3. Test the API

Visit `http://localhost:5000` to see API information.

Health check: `http://localhost:5000/api/health`

## API Endpoints

### Students
- `POST /api/students` - Register new student
- `GET /api/students` - Get all students
- `GET /api/students/<id>` - Get student by ID
- `DELETE /api/students/<id>` - Delete student

### Attendance
- `POST /api/attendance/mark` - Mark attendance with face recognition
- `GET /api/attendance` - Get all records (supports date filtering)
- `GET /api/attendance/today` - Get today's attendance
- `GET /api/attendance/student/<id>` - Get student's attendance history

### Statistics
- `GET /api/statistics` - Get comprehensive statistics

## Database

SQLite database is automatically created at `backend/data/database.db`

Photos are stored in `backend/data/photos/`

## Face Recognition

Uses `face_recognition` library (based on dlib) for accurate face detection and recognition.

- Tolerance: 0.6 (configurable in config.py)
- Minimum samples: 5 (configurable)
- Encoding: 128-dimensional face encoding

## Troubleshooting

### CMake Error (dlib installation)
If you get CMake errors when installing face_recognition:
```bash
pip install cmake
pip install dlib
pip install face-recognition
```

### Windows Users
You may need Visual Studio Build Tools for dlib.
Download from: https://visualstudio.microsoft.com/downloads/

Alternatively, use pre-built wheels:
```bash
pip install dlib-binary
```

## Configuration

Edit `config.py` to change:
- Database path
- Upload folder
- Face recognition tolerance
- CORS origins
- etc.
