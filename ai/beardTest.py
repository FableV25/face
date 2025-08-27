import requests
from PIL import Image

API_KEY = "nscUOgNVsFxg2Pwc2p86J86ohMRkHr5X"
API_SECRET = "NwGz11UoYsOEjMSxnkB9GPKQUZYopOty"
IMAGE_PATH = "C:/Users/Fabian Puentes/Desktop/face/ai/photos/DSC_6224-min.JPG"  # replace with your image file

url = "https://api-us.faceplusplus.com/facepp/v3/detect"

def resize_image(input_path, output_path, max_size=4096):
    img = Image.open(input_path)
    width, height = img.size

    # Only resize if too big
    if width > max_size or height > max_size:
        # Scale down while keeping aspect ratio
        ratio = min(max_size / width, max_size / height)
        new_size = (int(width * ratio), int(height * ratio))
        img = img.resize(new_size, Image.LANCZOS)
        print(f"Resized from {width}x{height} -> {new_size}")
    else:
        print(f"No resize needed: {width}x{height}")

    img.save(output_path)

# Example usage
resize_image("test_big.jpg", "test_resized.jpg")

params = {
    "api_key": API_KEY,
    "api_secret": API_SECRET,
    "return_attributes": "gender,age,smiling,emotion,ethnicity,beauty,skinstatus,eyestatus,headpose,facequality,blur,eyegaze,mouthstatus"
}

files = {"image_file": open(IMAGE_PATH, "rb")}

response = requests.post(url, data=params, files=files)

print("Status code:", response.status_code)
print("Raw text:", response.text)

print(response.json())
