try:
    import face_recognition
    FACE_RECOGNITION_AVAILABLE = True
except ImportError:
    FACE_RECOGNITION_AVAILABLE = False
    print("⚠️  face_recognition (dlib) library not available. Face detection features will not work.")

import numpy as np
import cv2
import base64
import json
from PIL import Image
import io


class FaceRecognitionService:
    """Service for face recognition operations"""
    
    def __init__(self, tolerance=0.6):
        self.tolerance = tolerance
    
    def base64_to_image(self, base64_string):
        """Convert base64 string to numpy array (image)"""
        try:
            # Remove data URL prefix if present
            if ',' in base64_string:
                base64_string = base64_string.split(',')[1]
            
            # Decode base64
            image_data = base64.b64decode(base64_string)
            
            # Convert to PIL Image
            image = Image.open(io.BytesIO(image_data))
            
            # Convert to RGB if needed
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Convert to numpy array
            return np.array(image)
        except Exception as e:
            print(f"Error converting base64 to image: {e}")
            return None
    
    def encode_face(self, image_data):
        """
        Encode a single face from image data
        Returns the face encoding or None if no face found
        """
        if not FACE_RECOGNITION_AVAILABLE:
            raise Exception("face_recognition (dlib) library is not available. Cannot encode face.")
        
        try:
            # Convert base64 to image if needed
            if isinstance(image_data, str):
                image = self.base64_to_image(image_data)
            else:
                image = image_data
            
            if image is None:
                return None
            
            # Find face locations
            face_locations = face_recognition.face_locations(image)
            
            if len(face_locations) == 0:
                print("No face detected in image")
                return None
            
            if len(face_locations) > 1:
                print(f"Warning: Multiple faces detected ({len(face_locations)}), using first one")
            
            # Get face encoding
            face_encodings = face_recognition.face_encodings(image, face_locations)
            
            if len(face_encodings) > 0:
                return face_encodings[0]
            
            return None
        except Exception as e:
            print(f"Error encoding face: {e}")
            return None
    
    def encode_multiple_faces(self, image_data_list):
        """
        Encode multiple face samples and return averaged encoding
        This improves recognition accuracy
        """
        encodings = []
        
        for i, image_data in enumerate(image_data_list):
            encoding = self.encode_face(image_data)
            if encoding is not None:
                encodings.append(encoding)
            else:
                print(f"Failed to encode sample {i+1}/{len(image_data_list)}")
        
        if len(encodings) == 0:
            return None
        
        # Average all encodings for better accuracy
        avg_encoding = np.mean(encodings, axis=0)
        
        print(f"Successfully encoded {len(encodings)}/{len(image_data_list)} samples")
        
        return avg_encoding.tolist()
    
    def recognize_face(self, image_data, known_encodings_dict):
        """
        Recognize a face from image data
        
        Args:
            image_data: Base64 image string or numpy array
            known_encodings_dict: Dict of {student_id: encoding_list}
        
        Returns:
            student_id if recognized, None otherwise
        """
        if not FACE_RECOGNITION_AVAILABLE:
            return None, "face_recognition (dlib) library not available. Please install it."
        
        try:
            # Encode the face from input image
            face_encoding = self.encode_face(image_data)
            
            if face_encoding is None:
                return None, "No face detected in image"
            
            # Prepare known encodings
            known_student_ids = []
            known_encodings = []
            
            for student_id, encoding_json in known_encodings_dict.items():
                try:
                    encoding = json.loads(encoding_json)
                    known_student_ids.append(student_id)
                    known_encodings.append(encoding)
                except:
                    print(f"Error loading encoding for {student_id}")
                    continue
            
            if len(known_encodings) == 0:
                return None, "No registered students found"
            
            # Compare faces
            matches = face_recognition.compare_faces(
                known_encodings, 
                face_encoding, 
                tolerance=self.tolerance
            )
            
            # Calculate face distances
            face_distances = face_recognition.face_distance(known_encodings, face_encoding)
            
            # Find best match
            if True in matches:
                best_match_index = np.argmin(face_distances)
                if matches[best_match_index]:
                    confidence = 1 - face_distances[best_match_index]
                    student_id = known_student_ids[best_match_index]
                    return student_id, f"Recognized with {confidence:.2%} confidence"
            
            return None, "Face not recognized"
        
        except Exception as e:
            print(f"Error in face recognition: {e}")
            return None, f"Recognition error: {str(e)}"
    
    def detect_face(self, image_data):
        """
        Detect if there's a face in the image
        Returns True if face detected, False otherwise
        """
        if not FACE_RECOGNITION_AVAILABLE:
            return False
        
        try:
            if isinstance(image_data, str):
                image = self.base64_to_image(image_data)
            else:
                image = image_data
            
            if image is None:
                return False
            
            face_locations = face_recognition.face_locations(image)
            return len(face_locations) > 0
        except:
            return False
    
    def save_encoding_to_json(self, encoding):
        """Convert numpy array encoding to JSON string"""
        if isinstance(encoding, np.ndarray):
            encoding = encoding.tolist()
        return json.dumps(encoding)
    
    def load_encoding_from_json(self, json_string):
        """Convert JSON string to numpy array encoding"""
        return np.array(json.loads(json_string))
