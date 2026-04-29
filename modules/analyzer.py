from deepface import DeepFace
import cv2

def analyze_demographics(image_path):
    """
    Analyzes an image for Race, Age, and Gender.
    Returns a dictionary of results or None if no face is found.
    """
    try:
        # DeepFace analysis
        # enforce_detection=False prevents crash if face is unclear (it will return closest guess or error later)
        objs = DeepFace.analyze(
            img_path=image_path, 
            actions=['age', 'gender', 'race'],
            enforce_detection=False,
            detector_backend='opencv' 
        )
        
        # DeepFace returns a list of dictionaries (one for each face). We take the first one.
        result = objs[0]
        
        # Structure the data for our frontend
        data = {
            "age": result['age'],
            "gender": result['dominant_gender'],
            "dominant_race": result['dominant_race'],
            "race_probs": result['race'] # Full breakdown of probabilities
        }
        return data

    except Exception as e:
        print(f"Error in DeepFace Analysis: {e}")
        return None