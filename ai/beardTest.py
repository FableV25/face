import requests

API_KEY = "nscUOgNVsFxg2Pwc2p86J86ohMRkHr5X"
API_SECRET = "NwGz11UoYsOEjMSxnkB9GPKQUZYopOty"
IMAGE_PATH = "C:/Users/Fabian Puentes/Desktop/face/ai/photos/DSC_6224-minResFix.JPG"  # replace with your image file

url = "https://api-us.faceplusplus.com/facepp/v3/detect"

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
