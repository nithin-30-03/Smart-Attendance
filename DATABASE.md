# Database Schema

**Database:** SQLite  
**Location:** `backend/data/database.db`

---

## Tables

### 1. students

Stores registered student information and face recognition data.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | Integer | PRIMARY KEY | Auto-increment ID |
| `student_id` | String(50) | UNIQUE, NOT NULL, INDEXED | Unique student identifier |
| `name` | String(100) | NOT NULL | Student full name |
| `email` | String(100) | - | Email address |
| `department` | String(100) | - | Department name |
| `year` | String(10) | - | Year of study |
| `phone` | String(20) | - | Phone number |
| `photo_path` | String(255) | - | Path to profile photo |
| `face_encoding` | Text | - | Face recognition data (JSON array) |
| `registered_date` | DateTime | DEFAULT: now | Registration timestamp |

---

### 2. attendance

Stores attendance records linked to students.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | Integer | PRIMARY KEY | Auto-increment ID |
| `student_id` | String(50) | FOREIGN KEY → students, INDEXED | Student reference |
| `timestamp` | DateTime | DEFAULT: now, INDEXED | Attendance timestamp |
| `status` | String(20) | DEFAULT: 'present' | Attendance status |

---

## Relationships

```
students (1) ──────< (many) attendance
           student_id
```

- One student can have many attendance records
- Deleting a student cascades to delete all their attendance records

---

## ER Diagram

```mermaid
erDiagram
    STUDENTS {
        int id PK
        string student_id UK
        string name
        string email
        string department
        string year
        string phone
        string photo_path
        text face_encoding
        datetime registered_date
    }
    
    ATTENDANCE {
        int id PK
        string student_id FK
        datetime timestamp
        string status
    }
    
    STUDENTS ||--o{ ATTENDANCE : "has"
```
