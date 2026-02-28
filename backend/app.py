from flask import Flask, send_from_directory, jsonify, session, redirect
from flask_cors import CORS
from config import config
from models import db
import os


def create_app(config_name='development'):
    """Application factory"""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    CORS(app, origins=app.config['CORS_ORIGINS'])
    
    # Create data directories
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(app.config['FACE_ENCODINGS_FOLDER'], exist_ok=True)
    os.makedirs(os.path.dirname(app.config['SQLALCHEMY_DATABASE_URI'].replace('sqlite:///', '')), exist_ok=True)
    
    # Register blueprints
    from routes.students import students_bp
    from routes.attendance import attendance_bp
    from routes.statistics import statistics_bp
    from routes.auth import auth_bp
    
    app.register_blueprint(students_bp, url_prefix='/api/students')
    app.register_blueprint(attendance_bp, url_prefix='/api/attendance')
    app.register_blueprint(statistics_bp, url_prefix='/api/statistics')
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    
    # Photo serving route
    @app.route('/api/photos/<filename>')
    def serve_photo(filename):
        """Serve student photos"""
        return send_from_directory(app.config['UPLOAD_FOLDER'], filename)
    
    # Health check route
    @app.route('/api/health')
    def health_check():
        """Health check endpoint"""
        return jsonify({
            'status': 'healthy',
            'message': 'Smart Attendance API is running'
        }), 200
    
    # Root Route - Serve index.html
    @app.route('/')
    def serve_index():
        """Serve the frontend application"""
        # Get the root directory (parent of backend)
        root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        return send_from_directory(root_dir, 'index.html')

    # Serve Static Files (CSS, JS, etc.)
    @app.route('/<path:filename>')
    def serve_static(filename):
        """Serve static files from root directory"""
        root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        
        # Security: Prevent accessing backend code
        if 'backend' in filename or '.py' in filename or '.db' in filename:
            return jsonify({'error': 'Access denied'}), 403

        # Auth Check: Protect Admin Pages
        admin_pages = ['students.html', 'records.html', 'register.html']
        if filename in admin_pages:
            if not session.get('logged_in'):
                return jsonify({'error': 'Unauthorized'}), 401
            
        return send_from_directory(root_dir, filename)

    # API Information route moved to /api
    @app.route('/api')
    def api_info():
        """API information"""
        return jsonify({
            'name': 'Smart Attendance API',
            'version': '1.0.0',
            'endpoints': {
                'students': '/api/students',
                'attendance': '/api/attendance',
                'statistics': '/api/statistics',
                'health': '/api/health',
                'auth': '/api/auth/login'
            }
        }), 200
    
    # Create database tables
    with app.app_context():
        db.create_all()
        print("Database tables created successfully")
    
    return app


if __name__ == '__main__':
    app = create_app()
    print("\n" + "="*50)
    print("🎯 Smart Attendance Backend Server")
    print("="*50)
    print("Server running on: http://localhost:5000")
    print("API Documentation: http://localhost:5000")
    print("Health Check: http://localhost:5000/api/health")
    print("="*50 + "\n")
    app.run(debug=True, host='0.0.0.0', port=5000)
