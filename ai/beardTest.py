import requests
import json
from pathlib import Path

API_KEY = "nscUOgNVsFxg2Pwc2p86J86ohMRkHr5X"
API_SECRET = "NwGz11UoYsOEjMSxnkB9GPKQUZYopOty"

def analyze_photo(image_path):
    """Analyze a photo and return clean, simplified results"""
    
    url = "https://api-us.faceplusplus.com/facepp/v3/detect"
    
    params = {
        "api_key": API_KEY,
        "api_secret": API_SECRET,
        "return_attributes": "gender,age,smiling,emotion,ethnicity,beauty,skinstatus,eyestatus,headpose,facequality,blur,eyegaze,mouthstatus,glass"
    }
    
    try:
        with open(image_path, "rb") as image_file:
            files = {"image_file": image_file}
            response = requests.post(url, data=params, files=files)
            
        if response.status_code != 200:
            return {"error": f"API request failed with status {response.status_code}"}
            
        data = response.json()
        
        if not data.get('faces'):
            return {"error": "No faces detected in image"}
        
        # Process each face found
        results = []
        for i, face in enumerate(data['faces']):
            clean_face = process_face_data(face, image_path)
            clean_face['face_number'] = i + 1
            results.append(clean_face)
        
        return {
            "image_path": str(image_path),
            "total_faces": len(results),
            "faces": results
        }
        
    except Exception as e:
        return {"error": str(e)}
    

def process_face_data(face_data, image_path):
    """Convert messy Face++ data into clean, simple tags"""
    
    attrs = face_data.get('attributes', {})
    clean_data = {
        "image_reference": Path(image_path).name,
        "face_token": face_data.get('face_token', ''),
    }
    
    # Basic info
    clean_data['gender'] = attrs.get('gender', {}).get('value', 'Unknown')
    clean_data['age'] = attrs.get('age', {}).get('value', 'Unknown')
    
    # Glasses
    glass_info = attrs.get('glass', {}).get('value', 'None')
    clean_data['glasses'] = glass_info if glass_info != "None" else "No glasses"
    
    # Emotion (get the highest one)
    emotions = attrs.get('emotion', {})
    if emotions:
        main_emotion = max(emotions.items(), key=lambda x: x[1] if isinstance(x[1], (int, float)) else 0)
        clean_data['emotion'] = main_emotion[0].capitalize()
        clean_data['emotion_confidence'] = f"{main_emotion[1]:.1f}%"
    
    # Smile
    smile_val = attrs.get('smile', {}).get('value', 0)
    clean_data['smiling'] = "Yes" if smile_val > 50 else "No"
    
    # Face quality
    quality_val = attrs.get('facequality', {}).get('value', 0)
    if quality_val > 80:
        clean_data['image_quality'] = "High"
    elif quality_val > 60:
        clean_data['image_quality'] = "Medium"
    else:
        clean_data['image_quality'] = "Low"
    
    # Blur detection
    blur_val = attrs.get('blur', {}).get('blurness', {}).get('value', 0)
    clean_data['blurry'] = "Yes" if blur_val > 50 else "No"
    
    # Eye status (simplified)
    eye_status = attrs.get('eyestatus', {})
    if eye_status:
        left_eye = eye_status.get('left_eye_status', {})
        right_eye = eye_status.get('right_eye_status', {})
        
        # Check if eyes are open (looking for highest probability)
        left_open = left_eye.get('normal_glass_eye_open', 0) + left_eye.get('no_glass_eye_open', 0)
        right_open = right_eye.get('normal_glass_eye_open', 0) + right_eye.get('no_glass_eye_open', 0)
        
        clean_data['eyes_open'] = "Yes" if (left_open > 50 and right_open > 50) else "No"
    
    # Mouth status
    mouth = attrs.get('mouthstatus', {})
    if mouth:
        mouth_open = mouth.get('open', 0)
        clean_data['mouth_open'] = "Yes" if mouth_open > 50 else "No"
        
        mask = mouth.get('surgical_mask_or_respirator', 0)
        clean_data['wearing_mask'] = "Yes" if mask > 50 else "No"
    
    # Skin status (simplified)
    skin = attrs.get('skinstatus', {})
    if skin:
        acne = skin.get('acne', 0)
        clean_data['clear_skin'] = "No" if acne > 30 else "Yes"
    
    # Head pose (simplified)
    headpose = attrs.get('headpose', {})
    if headpose:
        yaw = abs(headpose.get('yaw_angle', 0))
        pitch = abs(headpose.get('pitch_angle', 0))
        
        if yaw > 30 or pitch > 30:
            clean_data['head_position'] = "Turned away"
        elif yaw > 15 or pitch > 15:
            clean_data['head_position'] = "Slightly turned"
        else:
            clean_data['head_position'] = "Facing forward"
    
    return clean_data

def save_results(results, output_file="face_analysis_results.json"):
    """Save results to a JSON file"""
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)
    print(f"Results saved to {output_file}")

# Example usage
if __name__ == "__main__":
    IMAGE_PATH = "C:/Users/Fabian Puentes/Desktop/face/ai/photos/indianMan.JPG"
    
    print("Analyzing photo...")
    results = analyze_photo(IMAGE_PATH)
    
    print("\n" + "="*50)
    print("CLEAN RESULTS:")
    print("="*50)
    print(json.dumps(results, indent=2))
    
    # Save to file
    save_results(results)
    
    # Also show just the tags for the first face
    if results.get('faces'):
        print("\n" + "="*30)
        print("SIMPLE TAGS FOR FIRST FACE:")
        print("="*30)
        first_face = results['faces'][0]
        for key, value in first_face.items():
            if key not in ['face_token', 'image_reference']:
                print(f"{key}: {value}")