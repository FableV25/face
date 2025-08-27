from PIL import Image
import os

def resize_to_4096(input_path):
    # Open the image
    img = Image.open(input_path)

    # Resize while keeping aspect ratio, fitting into 4096x4096
    img.thumbnail((4096, 4096), Image.LANCZOS)

    # Build output path with "ResFix"
    base, ext = os.path.splitext(input_path)
    output_path = f"{base}ResFix{ext}"

    # Save as JPG
    img.save(output_path, "JPEG", quality=95)

    print(f"✅ Image saved as {output_path} with size {img.size}")

# Example usage
resize_to_4096("C:/Users/Fabian Puentes/Desktop/face/ai/photos/DSC_6224-min.JPG", "output.jpg")
