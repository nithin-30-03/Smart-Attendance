from flask import Blueprint, request, jsonify, current_app
from models import db, Student
from services.face_recognition_service import FaceRecognitionService
import os
import base64
import json
import re

students_bp = Blueprint('students', __name__)
face_service = FaceRecognitionService()


@students_bp.route('', methods=['GET'])
def get_all_students():
    """Get all students"""
    try:
        students = Student.query.all()
        return jsonify({
            'success': True,
            'students': [student.to_dict() for student in students]
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@students_bp.route('/<student_id>', methods=['GET'])
def get_student(student_id):
    """Get specific student"""
    try:
        student = Student.query.filter_by(student_id=student_id).first()
        
        if not student:
            return jsonify({
                'success': False,
                'error': 'Student not found'
            }), 404
        
        return jsonify({
            'success': True,
            'student': student.to_dict()
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@students_bp.route('', methods=['POST'])
def register_student():
    """Register a new student with face samples"""
    try:
        data = request.get_json()
        
        # Support both 'id' and 'student_id' field names for compatibility
        student_id = data.get('id') or data.get('student_id')
        
        # Validate required fields
        required_fields = ['name', 'photo', 'samples']
        for field in required_fields:
            if field not in data:
                return jsonify({
                    'success': False,
                    'error': f'Missing required field: {field}'
                }), 400
        
        if not student_id:
            return jsonify({
                'success': False,
                'error': 'Missing required field: student_id or id'
            }), 400
        
        # Validate student ID format (alphanumeric, 3-20 chars)
        if not re.match(r'^[A-Za-z0-9]{3,20}$', student_id):
            return jsonify({
                'success': False,
                'error': 'Student ID must be 3-20 alphanumeric characters'
            }), 400
        
        # Validate email format if provided
        email = data.get('email', '')
        if email and not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', email):
            return jsonify({
                'success': False,
                'error': 'Invalid email format'
            }), 400
        
        # Check if student already exists
        existing_student = Student.query.filter_by(student_id=student_id).first()
        if existing_student:
            return jsonify({
                'success': False,
                'error': f'Student ID {student_id} already exists'
            }), 400
        
        # Encode face samples
        print(f"Encoding {len(data['samples'])} face samples...")
        face_encoding = face_service.encode_multiple_faces(data['samples'])
        
        if face_encoding is None:
            return jsonify({
                'success': False,
                'error': 'Failed to encode face samples. Please ensure clear face images.'
            }), 400
        
        # Save photo to disk
        photo_path = None
        try:
            photo_data = data['photo']
            if ',' in photo_data:
                photo_data = photo_data.split(',')[1]
            
            photo_bytes = base64.b64decode(photo_data)
            photo_filename = f"{student_id}.jpg"
            photo_path = os.path.join(current_app.config['UPLOAD_FOLDER'], photo_filename)
            
            with open(photo_path, 'wb') as f:
                f.write(photo_bytes)
            print(f"Photo saved: {photo_path}")
        except Exception as e:
            print(f"Error saving photo: {e}")
        
        # Create student record
        student = Student(
            student_id=student_id,
            name=data['name'],
            email=data.get('email'),
            department=data.get('department'),
            year=data.get('year'),
            phone=data.get('phone'),
            photo_path=photo_path,
            face_encoding=json.dumps(face_encoding)
        )
        
        db.session.add(student)
        db.session.commit()
        
        print(f"Student registered: {student_id} - {data['name']}")
        
        return jsonify({
            'success': True,
            'message': f"Student {data['name']} registered successfully",
            'student': student.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        print(f"Error registering student: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@students_bp.route('/<student_id>', methods=['DELETE'])
def delete_student(student_id):
    """Delete a student"""
    try:
        student = Student.query.filter_by(student_id=student_id).first()
        
        if not student:
            return jsonify({
                'success': False,
                'error': 'Student not found'
            }), 404
        
        # Delete photo file
        if student.photo_path and os.path.exists(student.photo_path):
            os.remove(student.photo_path)
        
        db.session.delete(student)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': f'Student {student_id} deleted successfully'
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
