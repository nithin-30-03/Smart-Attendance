from flask import Blueprint, request, jsonify, session, current_app
import os

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    """Admin login"""
    data = request.get_json()
    password = data.get('password')
    
    # Get admin password from env or default
    admin_password = os.environ.get('ADMIN_PASSWORD') or 'admin123'
    
    if password == admin_password:
        session['logged_in'] = True
        session['is_admin'] = True
        return jsonify({
            'success': True,
            'message': 'Login successful'
        })
    
    return jsonify({
        'success': False,
        'message': 'Invalid password'
    }), 401

@auth_bp.route('/logout', methods=['POST'])
def logout():
    """Admin logout"""
    session.clear()
    return jsonify({
        'success': True,
        'message': 'Logged out successfully'
    })

@auth_bp.route('/status', methods=['GET'])
def check_status():
    """Check login status"""
    return jsonify({
        'logged_in': session.get('logged_in', False),
        'is_admin': session.get('is_admin', False)
    })
