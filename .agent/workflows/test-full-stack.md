---
description: End-to-end testing of full stack application
---

# Full Stack Testing Workflow

Comprehensive end-to-end testing of the SMART-ATTENDANCE application.

## Prerequisites
- Backend dependencies installed
- Python installed
- Modern web browser

## Setup

### 1. Start Backend Server

**Terminal 1:**
```bash
cd c:\Users\nnith\OneDrive\Desktop\smart\backend
.\venv\Scripts\Activate.ps1
python app.py
```

Wait for: `Server running on: http://localhost:5000`

### 2. Start Frontend Server

**Terminal 2:**
// turbo
```bash
cd c:\Users\nnith\OneDrive\Desktop\smart
python -m http.server 8000
```

Wait for: `Serving HTTP on :: port 8000`

## End-to-End Test Scenarios

### Scenario 1: New Student Registration

1. Open http://localhost:8000/register.html
2. Fill in student details:
   - Student ID: TEST001
   - Name: Test Student
   - Email: test@example.com
   - Department: Computer Science
   - Year: 3
   - Phone: +1234567890
3. Click "Start Camera"
4. Grant camera permissions
5. Click "Start Capture"
6. Wait for 50 samples to be captured
7. Verify "Scan Complete" message
8. Click "Register Student"
9. Verify success notification
10. Check backend logs for API call

**Expected:**
- POST request to `/api/students`
- Student saved in database
- Face encodings generated
- Photo saved in `backend/data/photos/`

### Scenario 2: Mark Attendance

1. Open http://localhost:8000/attendance.html
2. Click "Start Recognition"
3. Grant camera permissions
4. Face the camera (with registered face)
5. Wait for recognition
6. Verify attendance marked
7. Check 3-second cooldown prevents duplicate marking
8. Verify student appears in "Today's Attendance" list

**Expected:**
- POST request to `/api/attendance/mark`
- Face recognized from database
- Attendance record created
- Cooldown prevents rapid re-logging

### Scenario 3: View Students

1. Open http://localhost:8000/students.html
2. Verify TEST001 appears in list
3. Test search: type "Test"
4. Verify filtering works
5. Test department filter
6. Test year filter

**Expected:**
- GET request to `/api/students`
- All students display with photos
- Filters work correctly

### Scenario 4: View Attendance Records

1. Open http://localhost:8000/records.html
2. Verify today's attendance shows
3. Test date range filter
4. Click "Export to CSV"
5. Open downloaded CSV file
6. Verify data is correct

**Expected:**
- GET request to `/api/attendance`
- Records display correctly
- CSV export contains all fields

### Scenario 5: Delete Student

1. Open http://localhost:8000/students.html
2. Find TEST001
3. Click delete button
4. Confirm deletion
5. Verify student removed from list
6. Check attendance records page
7. Verify attendance records also removed

**Expected:**
- DELETE request to `/api/students/TEST001`
- Student removed from database
- Associated attendance records removed

## Offline Mode Testing

### Scenario 6: Test localStorage Fallback

1. Stop backend server (Ctrl+C in Terminal 1)
2. Reload http://localhost:8000
3. Verify notification: "Using offline mode (localStorage)"
4. Register a new student (ID: LOCAL001)
5. Mark attendance (simulated recognition)
6. View students and records
7. Verify data persists in localStorage

**Expected:**
- No API calls made
- Data saved to browser localStorage
- All features work in offline mode

### Scenario 7: Backend Reconnection

1. Restart backend server
2. Reload frontend
3. Verify notification: "Connected to backend server"
4. Verify backend data displays (not localStorage data)

**Expected:**
- Backend connection detected
- API calls resume
- Backend database is source of truth

## Performance Testing

### Test 1: Multiple Students
- Register 10+ students
- Verify performance remains good
- Check database size

### Test 2: Multiple Attendance Records
- Mark attendance for multiple students
- Check records page load time
- Verify CSV export works with large dataset

## Security Testing

### Test 1: Duplicate Prevention
- Try registering same student ID twice
- Expected: Error message

### Test 2: Invalid Data
- Try submitting form with invalid email
- Try submitting form with invalid phone
- Expected: Validation errors

## Browser Compatibility

Test on multiple browsers:
- [ ] Chrome
- [ ] Firefox
- [ ] Edge
- [ ] Safari (if available)

## Final Verification

- [ ] All API endpoints working
- [ ] All frontend pages working
- [ ] Backend/frontend integration working
- [ ] localStorage fallback working
- [ ] No console errors
- [ ] No broken links
- [ ] Camera permissions working
- [ ] Data persistence working
- [ ] CSV export working
- [ ] All features tested successfully
