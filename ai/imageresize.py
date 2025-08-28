from PIL import Image
import os

def resize_and_optimize(input_path, max_size_mb=2, max_resolution=4096):
    """
    Resize image if resolution exceeds max_resolution OR file size exceeds max_size_mb
    Only processes if either condition is met, otherwise leaves file unchanged
    """
    # Get file size in MB
    file_size_mb = os.path.getsize(input_path) / (1024 * 1024)
    
    # Open the image to check resolution
    img = Image.open(input_path)
    width, height = img.size
    max_dimension = max(width, height)
    
    # Check if processing is needed
    needs_resize = max_dimension > max_resolution
    needs_compression = file_size_mb > max_size_mb
    
    if not needs_resize and not needs_compression:
        print(f"No processing needed: File size: {file_size_mb:.2f}MB, Max dimension: {max_dimension}px")
        return
    
    print(f"Processing needed - File size: {file_size_mb:.2f}MB, Max dimension: {max_dimension}px")
    
    # Resize if resolution exceeds limit
    if needs_resize:
        print(f"Resizing from {img.size} to fit within {max_resolution}x{max_resolution}")
        img.thumbnail((max_resolution, max_resolution), Image.LANCZOS)
    
    # Build output path with "ResFix"
    base, ext = os.path.splitext(input_path)
    output_path = f"{base}ResFix{ext}"
    
    # Start with high quality and reduce if file size is still too large
    quality = 95
    
    while quality > 10:  # Don't go below 10% quality
        # Save to a temporary location to check file size
        temp_path = f"{base}_temp{ext}"
        img.save(temp_path, "JPEG", quality=quality)
        
        # Check file size
        temp_size_mb = os.path.getsize(temp_path) / (1024 * 1024)
        
        if temp_size_mb <= max_size_mb:
            # File size is acceptable, move to final location
            os.rename(temp_path, output_path)
            print(f"Optimized: Image saved as {output_path}")
            print(f"Final size: {img.size}, File size: {temp_size_mb:.2f}MB, Quality: {quality}%")
            return
        else:
            # File still too large, reduce quality and try again
            os.remove(temp_path)
            quality -= 5
    
    # If we get here, even at minimum quality it's too large
    # Save at minimum quality anyway
    img.save(output_path, "JPEG", quality=10)
    final_size_mb = os.path.getsize(output_path) / (1024 * 1024)
    print(f"Warning: Could not reduce file size below {max_size_mb}MB")
    print(f"Final: Image saved as {output_path}")
    print(f"Final size: {img.size}, File size: {final_size_mb:.2f}MB, Quality: 10%")

# Example usage
resize_and_optimize("C:/Users/Fabian Puentes/Desktop/face/ai/photos/1.JPG")

# You can also customize the limits:
# resize_and_optimize("your_image.jpg", max_size_mb=1.5, max_resolution=3000)