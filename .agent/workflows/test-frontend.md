---
description: Test frontend pages and features
---

# Frontend Testing Workflow

Follow these steps to test all frontend pages and features.

## Prerequisites
- Python installed (for simple HTTP server)
- Modern web browser (Chrome, Firefox, Edge)

## Steps

### 1. Navigate to project root
```bash
cd c:\Users\nnith\OneDrive\Desktop\smart
```

### 2. Start HTTP server
// turbo
```bash
python -m http.server 8000
```

Expected output:
```
Serving HTTP on :: port 8000 (http://[::]:8000/) ...
```

### 3. Open browser to landing page
Open: http://localhost:8000

**Test checklist:**
- [ ] Page loads without errors
- [ ] Navigation menu visible
- [ ] All links work (Register, Attendance, Students, Records)
- [ ] Responsive design works (resize browser)
- [ ] No console errors

### 4. Test Registration Page
Navigate to: http://localhost:8000/register.html

**Test checklist:**
- [ ] Form fields display correctly
- [ ] Camera button works
- [ ] Camera permission requested
- [ ] Video feed displays
- [ ] "Start Capture" button works
- [ ] Sample counter increments (0/50)
- [ ] Capture stops at 50 samples
- [ ] "Scan Complete" message appears
- [ ] Registration form submits
- [ ] Success notification appears

### 5. Test Attendance Page
Navigate to: http://localhost:8000/attendance.html

**Test checklist:**
- [ ] "Start Recognition" button works
- [ ] Camera activates
- [ ] Recognition status displays
- [ ] 3-second cooldown works (prevents rapid re-logging)
- [ ] Today's attendance list displays
- [ ] Attendance count updates

### 6. Test Students Page
Navigate to: http://localhost:8000/students.html

**Test checklist:**
- [ ] Student list displays
- [ ] Student cards show photo, name, details
- [ ] Search functionality works
- [ ] Department filter works
- [ ] Year filter works
- [ ] Delete button works
- [ ] Confirmation dialog appears

### 7. Test Records Page
Navigate to: http://localhost:8000/records.html

**Test checklist:**
- [ ] Attendance records display
- [ ] Date filter works
- [ ] Statistics show correctly
- [ ] CSV export button works
- [ ] Downloaded CSV contains correct data
- [ ] Search functionality works

## Backend Integration Tests

If backend is running (http://localhost:5000):

### 8. Test with Backend Connected
- [ ] Check notification: "Connected to backend server"
- [ ] Register a student (should use API)
- [ ] Mark attendance (should use real face recognition)
- [ ] Verify data persists in backend database

### 9. Test Fallback to localStorage
- [ ] Stop backend server
- [ ] Reload page
- [ ] Check notification: "Using offline mode (localStorage)"
- [ ] Register a student (should use localStorage)
- [ ] Mark attendance (should use simulated recognition)
- [ ] Verify data persists in browser localStorage

## Browser Console Checks

Open Developer Tools (F12) and check:
- [ ] No JavaScript errors
- [ ] API requests succeed (if backend running)
- [ ] localStorage operations work
- [ ] Camera permissions granted
