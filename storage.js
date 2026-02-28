// ============================================
// STORAGE.JS - Data Management Module
// ============================================

// Storage keys
const STORAGE_KEYS = {
    STUDENTS: 'smart_attendance_students',
    ATTENDANCE: 'smart_attendance_records'
};

// ============================================
// STUDENT MANAGEMENT
// ============================================

/**
 * Get all students from localStorage
 * @returns {Array} Array of student objects
 */
function getAllStudents() {
    const data = localStorage.getItem(STORAGE_KEYS.STUDENTS);
    return data ? JSON.parse(data) : [];
}

/**
 * Get student by ID
 * @param {string} studentId - Student ID
 * @returns {Object|null} Student object or null if not found
 */
function getStudentById(studentId) {
    const students = getAllStudents();
    return students.find(s => s.student_id === studentId || s.id === studentId) || null;
}

/**
 * Save a new student
 * @param {Object} studentData - Student data object
 * @returns {boolean} Success status
 */
function saveStudent(studentData) {
    try {
        const students = getAllStudents();

        // Check if student ID already exists (support both field names)
        const sid = studentData.student_id || studentData.id;
        if (students.some(s => (s.student_id || s.id) === sid)) {
            console.error('Student ID already exists');
            return false;
        }

        students.push(studentData);
        localStorage.setItem(STORAGE_KEYS.STUDENTS, JSON.stringify(students));
        return true;
    } catch (error) {
        console.error('Error saving student:', error);
        return false;
    }
}

/**
 * Update student data
 * @param {string} studentId - Student ID
 * @param {Object} updates - Updated data
 * @returns {boolean} Success status
 */
function updateStudent(studentId, updates) {
    try {
        const students = getAllStudents();
        const index = students.findIndex(s => s.id === studentId);

        if (index === -1) {
            console.error('Student not found');
            return false;
        }

        students[index] = { ...students[index], ...updates };
        localStorage.setItem(STORAGE_KEYS.STUDENTS, JSON.stringify(students));
        return true;
    } catch (error) {
        console.error('Error updating student:', error);
        return false;
    }
}

/**
 * Delete a student
 * @param {string} studentId - Student ID
 * @returns {boolean} Success status
 */
function deleteStudent(studentId) {
    try {
        const students = getAllStudents();
        const filtered = students.filter(s => s.id !== studentId);

        if (filtered.length === students.length) {
            console.error('Student not found');
            return false;
        }

        localStorage.setItem(STORAGE_KEYS.STUDENTS, JSON.stringify(filtered));

        // Also delete attendance records for this student
        const records = getAllAttendanceRecords();
        const filteredRecords = records.filter(r => r.id !== studentId);
        localStorage.setItem(STORAGE_KEYS.ATTENDANCE, JSON.stringify(filteredRecords));

        return true;
    } catch (error) {
        console.error('Error deleting student:', error);
        return false;
    }
}

// ============================================
// ATTENDANCE MANAGEMENT
// ============================================

/**
 * Get all attendance records
 * @returns {Array} Array of attendance records
 */
function getAllAttendanceRecords() {
    const data = localStorage.getItem(STORAGE_KEYS.ATTENDANCE);
    return data ? JSON.parse(data) : [];
}

/**
 * Get today's attendance records
 * @returns {Array} Array of today's attendance records
 */
function getTodayAttendance() {
    const records = getAllAttendanceRecords();
    const today = new Date();
    today.setHours(0, 0, 0, 0);

    return records.filter(record => {
        const recordDate = new Date(record.timestamp);
        recordDate.setHours(0, 0, 0, 0);
        return recordDate.getTime() === today.getTime();
    });
}

/**
 * Check if attendance is already marked for a student today
 * @param {string} studentId - Student ID
 * @returns {boolean} True if already marked
 */
function isAttendanceMarkedToday(studentId) {
    const todayRecords = getTodayAttendance();
    return todayRecords.some(record => {
        const recordId = record.id || record.student_id;
        return recordId === studentId;
    });
}

/**
 * Mark attendance for a student
 * @param {string} studentId - Student ID
 * @returns {boolean} Success status
 */
function markAttendance(studentId) {
    try {
        const student = getStudentById(studentId);

        if (!student) {
            console.error('Student not found');
            return false;
        }

        // Check if already marked today
        if (isAttendanceMarkedToday(studentId)) {
            console.warn('Attendance already marked for today');
            return false;
        }

        const records = getAllAttendanceRecords();
        const attendanceRecord = {
            id: studentId,
            student_id: studentId,
            name: student.name,
            photo: student.photo,
            department: student.department || '',
            timestamp: new Date().toISOString(),
            status: 'present'
        };

        records.push(attendanceRecord);
        localStorage.setItem(STORAGE_KEYS.ATTENDANCE, JSON.stringify(records));
        return true;
    } catch (error) {
        console.error('Error marking attendance:', error);
        return false;
    }
}

/**
 * Get attendance records for a specific student
 * @param {string} studentId - Student ID
 * @returns {Array} Array of attendance records for the student
 */
function getStudentAttendance(studentId) {
    const records = getAllAttendanceRecords();
    return records.filter(record => {
        const recordId = record.id || record.student_id;
        return recordId === studentId;
    });
}

/**
 * Get attendance records for a date range
 * @param {Date} fromDate - Start date
 * @param {Date} toDate - End date
 * @returns {Array} Array of attendance records in the date range
 */
function getAttendanceByDateRange(fromDate, toDate) {
    const records = getAllAttendanceRecords();

    return records.filter(record => {
        const recordDate = new Date(record.timestamp);
        return recordDate >= fromDate && recordDate <= toDate;
    });
}

/**
 * Delete all attendance records
 * @returns {boolean} Success status
 */
function clearAllAttendance() {
    try {
        localStorage.setItem(STORAGE_KEYS.ATTENDANCE, JSON.stringify([]));
        return true;
    } catch (error) {
        console.error('Error clearing attendance:', error);
        return false;
    }
}

/**
 * Delete all data (students and attendance)
 * @returns {boolean} Success status
 */
function clearAllData() {
    try {
        localStorage.removeItem(STORAGE_KEYS.STUDENTS);
        localStorage.removeItem(STORAGE_KEYS.ATTENDANCE);
        return true;
    } catch (error) {
        console.error('Error clearing all data:', error);
        return false;
    }
}

// ============================================
// EXPORT FUNCTIONALITY
// ============================================

/**
 * Export students to JSON
 * @returns {string} JSON string of all students
 */
function exportStudentsJSON() {
    const students = getAllStudents();
    return JSON.stringify(students, null, 2);
}

/**
 * Export attendance records to JSON
 * @returns {string} JSON string of all attendance records
 */
function exportAttendanceJSON() {
    const records = getAllAttendanceRecords();
    return JSON.stringify(records, null, 2);
}

/**
 * Import students from JSON
 * @param {string} jsonData - JSON string of students
 * @returns {boolean} Success status
 */
function importStudentsJSON(jsonData) {
    try {
        const students = JSON.parse(jsonData);
        localStorage.setItem(STORAGE_KEYS.STUDENTS, JSON.stringify(students));
        return true;
    } catch (error) {
        console.error('Error importing students:', error);
        return false;
    }
}

// ============================================
// DEMO DATA (for testing)
// ============================================

/**
 * Load demo data for testing
 */
function loadDemoData() {
    // Only load if no data exists
    if (getAllStudents().length > 0) {
        console.log('Data already exists, skipping demo data');
        return;
    }

    console.log('Loading demo data...');

    // Demo students with placeholder images
    const demoStudents = [
        {
            id: 'STU001',
            name: 'Alice Johnson',
            email: 'alice@example.com',
            department: 'Computer Science',
            year: '3',
            phone: '+1234567890',
            photo: 'data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" width="200" height="200"%3E%3Crect fill="%23667eea" width="200" height="200"/%3E%3Ctext x="50%25" y="50%25" dominant-baseline="middle" text-anchor="middle" font-family="sans-serif" font-size="80" fill="white"%3EAJ%3C/text%3E%3C/svg%3E',
            samples: Array(50).fill('demo_sample'),
            registeredDate: new Date().toISOString()
        },
        {
            id: 'STU002',
            name: 'Bob Smith',
            email: 'bob@example.com',
            department: 'Electronics',
            year: '2',
            phone: '+1234567891',
            photo: 'data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" width="200" height="200"%3E%3Crect fill="%23764ba2" width="200" height="200"/%3E%3Ctext x="50%25" y="50%25" dominant-baseline="middle" text-anchor="middle" font-family="sans-serif" font-size="80" fill="white"%3EBS%3C/text%3E%3C/svg%3E',
            samples: Array(50).fill('demo_sample'),
            registeredDate: new Date().toISOString()
        }
    ];

    demoStudents.forEach(student => saveStudent(student));
    console.log('Demo data loaded successfully');
}
