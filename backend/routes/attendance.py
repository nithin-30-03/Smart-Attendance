from flask import Blueprint, request, jsonify
from models import db, Student, Attendance
from services.face_recognition_service import FaceRecognitionService
from datetime import datetime, date

attendance_bp = Blueprint('attendance', __name__)
face_service = FaceRecognitionService()


@attendance_bp.route('/mark', methods=['POST'])
def mark_attendance():
    """Mark attendance using face recognition"""
    try:
        data = request.get_json()
        
        student_id = data.get('student_id')
        
        if 'image' not in data and not student_id:
            return jsonify({
                'success': False,
                'error': 'No image or student_id provided'
            }), 400
        
        if not student_id:
            # Get all registered students with their encodings
            students = Student.query.all()
            
            if len(students) == 0:
                return jsonify({
                    'success': False,
                    'recognized': False,
                    'message': 'No registered students found'
                }), 400
            
            # Prepare encodings dictionary
            known_encodings = {
                student.student_id: student.face_encoding 
                for student in students 
                if student.face_encoding
            }
            
            # Recognize face
            student_id, message = face_service.recognize_face(data['image'], known_encodings)
            
            if student_id is None:
                return jsonify({
                    'success': False,
                    'recognized': False,
                    'message': message
                }), 200
        
        # Verify student exists
        student = Student.query.filter_by(student_id=student_id).first()
        if not student:
            return jsonify({
                'success': False,
                'error': 'Student not found'
            }), 404
        
        # Check if already marked today - use datetime range for accurate comparison
        now = datetime.now()
        today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
        today_end = now.replace(hour=23, minute=59, second=59, microsecond=999999)
        
        existing_attendance = Attendance.query.filter(
            Attendance.student_id == student_id,
            Attendance.timestamp >= today_start,
            Attendance.timestamp <= today_end
        ).first()
        
        if existing_attendance:
            return jsonify({
                'success': False,
                'recognized': True,
                'already_marked': True,
                'student': student.to_dict(),
                'message': f'{student.name} already marked present today'
            }), 200
        
        # Mark attendance
        attendance = Attendance(
            student_id=student_id,
            status='present'
        )
        db.session.add(attendance)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'recognized': True,
            'student': student.to_dict(),
            'message': f'Attendance marked for {student.name}',
            'timestamp': attendance.timestamp.isoformat()
        }), 201
    
    except Exception as e:
        db.session.rollback()
        print(f"Error marking attendance: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@attendance_bp.route('', methods=['GET'])
def get_attendance_records():
    """Get attendance records with optional date filtering"""
    try:
        from_date = request.args.get('from_date')
        to_date = request.args.get('to_date')
        student_id = request.args.get('student_id')
        
        query = Attendance.query.options(db.joinedload(Attendance.student))
        
        # Filter by student if provided
        if student_id:
            query = query.filter_by(student_id=student_id)
        
        # Filter by date range if provided
        if from_date:
            try:
                from_datetime = datetime.fromisoformat(from_date)
                query = query.filter(Attendance.timestamp >= from_datetime)
            except:
                pass
        
        if to_date:
            try:
                to_datetime = datetime.fromisoformat(to_date)
                # Set to end of day
                to_datetime = to_datetime.replace(hour=23, minute=59, second=59)
                query = query.filter(Attendance.timestamp <= to_datetime)
            except:
                pass
        
        # Order by timestamp descending
        records = query.order_by(Attendance.timestamp.desc()).all()
        
        return jsonify({
            'success': True,
            'records': [record.to_dict() for record in records],
            'count': len(records)
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@attendance_bp.route('/today', methods=['GET'])
def get_today_attendance():
    """Get today's attendance records"""
    try:
        today = date.today()
        records = Attendance.query.filter(
            db.func.date(Attendance.timestamp) == today
        ).order_by(Attendance.timestamp.desc()).all()
        
        return jsonify({
            'success': True,
            'records': [record.to_dict() for record in records],
            'count': len(records),
            'date': today.isoformat()
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@attendance_bp.route('/student/<student_id>', methods=['GET'])
def get_student_attendance(student_id):
    """Get attendance history for a specific student"""
    try:
        records = Attendance.query.filter_by(
            student_id=student_id
        ).order_by(Attendance.timestamp.desc()).all()
        
        return jsonify({
            'success': True,
            'student_id': student_id,
            'records': [record.to_dict() for record in records],
            'count': len(records)
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
