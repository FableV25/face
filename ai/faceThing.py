import os
import json
from deepface import DeepFace

def analyze_images(folder_path, output_file="results.json"):
    results = []

    # Loop through all files in the folder
    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)

        # Only process image files
        if not file_name.lower().endswith((".jpg", ".jpeg", ".png")):
            continue

        try:
            print(f"Analyzing {file_name}...")
            analysis = DeepFace.analyze(
                img_path=file_path,
                actions=["age", "gender", "race"],  # what DeepFace can extract
                enforce_detection=False  # skip errors if no face is found
            )

            results.append({
                "file": file_name,
                "analysis": analysis
            })

        except Exception as e:
            print(f"Error analyzing {file_name}: {e}")
            results.append({
                "file": file_name,
                "error": str(e)
            })

    # Save results into a JSON file
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4, ensure_ascii=False)

    print(f"✅ Analysis complete. Results saved to {output_file}")


if __name__ == "__main__":
    folder = "C:/Users/Fabian Puentes/Desktop/face/ai/photos"  # change this to your folder path
    analyze_images(folder)
