from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Student(db.Model):
    """Student model"""
    __tablename__ = 'students'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.String(50), unique=True, nullable=False, index=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100))
    department = db.Column(db.String(100))
    year = db.Column(db.String(10))
    phone = db.Column(db.String(20))
    photo_path = db.Column(db.String(255))
    face_encoding = db.Column(db.Text)  # JSON string of face encoding array
    registered_date = db.Column(db.DateTime, default=datetime.now)
    
    # Relationship
    attendance_records = db.relationship('Attendance', backref='student', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'student_id': self.student_id,
            'name': self.name,
            'email': self.email,
            'department': self.department,
            'year': self.year,
            'phone': self.phone,
            'photo_url': f'/api/photos/{self.student_id}.jpg' if self.photo_path else None,
            'registered_date': self.registered_date.isoformat() if self.registered_date else None
        }
    
    def __repr__(self):
        return f'<Student {self.student_id}: {self.name}>'


class Attendance(db.Model):
    """Attendance model"""
    __tablename__ = 'attendance'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.String(50), db.ForeignKey('students.student_id'), nullable=False, index=True)
    timestamp = db.Column(db.DateTime, default=datetime.now, index=True)
    status = db.Column(db.String(20), default='present')
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'student_id': self.student_id,
            'name': self.student.name if self.student else 'Unknown',
            'photo_url': f'/api/photos/{self.student_id}.jpg' if self.student and self.student.photo_path else None,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None,
            'status': self.status
        }
    
    def __repr__(self):
        return f'<Attendance {self.student_id} at {self.timestamp}>'
