from flask import Blueprint, jsonify
from models import db, Student, Attendance
from datetime import datetime, date, timedelta
from sqlalchemy import func

statistics_bp = Blueprint('statistics', __name__)


@statistics_bp.route('', methods=['GET'])
def get_statistics():
    """Get attendance statistics"""
    try:
        # Total students
        total_students = Student.query.count()
        
        # Total attendance records
        total_records = Attendance.query.count()
        
        # Today's attendance - use datetime range for accurate comparison
        now = datetime.now()
        today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
        today_end = now.replace(hour=23, minute=59, second=59, microsecond=999999)
        
        today_count = Attendance.query.filter(
            Attendance.timestamp >= today_start,
            Attendance.timestamp <= today_end
        ).count()
        
        # Unique days with attendance (count distinct dates)
        unique_days_result = db.session.query(
            func.date(Attendance.timestamp)
        ).distinct().all()
        unique_days = len([d for d in unique_days_result if d[0] is not None])
        
        # Ensure unique_days is at least 1 if there are records
        if total_records > 0 and unique_days == 0:
            unique_days = 1
        
        # Average attendance percentage
        avg_attendance = 0
        if total_students > 0 and unique_days > 0:
            avg_attendance = round((total_records / (total_students * unique_days)) * 100, 2)
        
        # Department-wise statistics
        department_stats = db.session.query(
            Student.department,
            func.count(Student.id).label('count')
        ).filter(
            Student.department.isnot(None),
            Student.department != ''
        ).group_by(Student.department).all()
        
        department_dict = {dept: count for dept, count in department_stats}
        
        # Year-wise statistics
        year_stats = db.session.query(
            Student.year,
            func.count(Student.id).label('count')
        ).filter(
            Student.year.isnot(None),
            Student.year != ''
        ).group_by(Student.year).all()
        
        year_dict = {year: count for year, count in year_stats}
        
        return jsonify({
            'success': True,
            'statistics': {
                'total_students': total_students,
                'total_records': total_records,
                'today_present': today_count,
                'unique_days': unique_days,
                'average_attendance': avg_attendance,
                'department_stats': department_dict,
                'year_stats': year_dict
            }
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
