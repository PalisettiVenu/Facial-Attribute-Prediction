import cv2
import mediapipe as mp
import numpy as np

def process_mesh(image_path, output_path):
    """
    Detects facial landmarks, draws a futuristic mesh, and saves the new image.
    Returns: True if successful, False otherwise.
    """
    
    # Initialize MediaPipe Face Mesh
    mp_face_mesh = mp.solutions.face_mesh
    
    with mp_face_mesh.FaceMesh(
        static_image_mode=True,
        max_num_faces=1,
        refine_landmarks=True,
        min_detection_confidence=0.5
    ) as face_mesh:
        
        # Read image
        image = cv2.imread(image_path)
        if image is None:
            return False
            
        # Convert BGR to RGB for MediaPipe
        results = face_mesh.process(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
        
        # If no face detected, return False
        if not results.multi_face_landmarks:
            return False
            
        # Draw the Mesh
        h, w, _ = image.shape
        annotated_image = image.copy()
        
        for face_landmarks in results.multi_face_landmarks:
            # Draw the 468 landmarks as a "Cyberpunk" style mesh
            for landmark in face_landmarks.landmark:
                x = int(landmark.x * w)
                y = int(landmark.y * h)
                
                # Draw small neon cyan dots
                cv2.circle(annotated_image, (x, y), 1, (0, 255, 255), -1)
            
            # Draw line between eyes (Visual effect)
            if len(face_landmarks.landmark) > 473:
                left_eye = face_landmarks.landmark[468]
                right_eye = face_landmarks.landmark[473]
                
                l_x, l_y = int(left_eye.x * w), int(left_eye.y * h)
                r_x, r_y = int(right_eye.x * w), int(right_eye.y * h)
                
                cv2.line(annotated_image, (l_x, l_y), (r_x, r_y), (0, 0, 255), 2)
            
        # Save the processed image
        cv2.imwrite(output_path, annotated_image)
        return True