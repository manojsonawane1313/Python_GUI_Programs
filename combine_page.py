# file must be in numaric sequence

from PIL import Image
import os
import re

def numeric_sort_key(s):
    return [int(text) if text.isdigit() else text for text in re.split(r'(\d+)', s)]

def combine_images(input_folder, output_folder):
    # Get a list of all image files in the input folder and sort them numerically
    image_files = sorted([f for f in os.listdir(input_folder) if f.lower().endswith(('jpg', 'jpeg', 'png'))], key=numeric_sort_key)
    
    # Ensure output folder exists
    os.makedirs(output_folder, exist_ok=True)
    
    # Process images in pairs
    for i in range(0, len(image_files), 2):
        images = []
        
        for j in range(2):
            if i + j < len(image_files):
                img_path = os.path.join(input_folder, image_files[i + j])
                try:
                    images.append(Image.open(img_path))
                except Exception as e:
                    print(f"Error opening image {img_path}: {e}")
        
        if len(images) == 2:
            # Combine images horizontally
            total_width = images[0].width + images[1].width
            max_height = max(images[0].height, images[1].height)
            combined_image = Image.new('RGB', (total_width, max_height))
            combined_image.paste(images[0], (0, 0))
            combined_image.paste(images[1], (images[0].width, 0))
        elif len(images) == 1:
            combined_image = images[0]
        else:
            continue

        # Save the combined image
        combined_image_path = os.path.join(output_folder, f"combined_{i//2 + 1}.jpg")
        try:
            combined_image.save(combined_image_path)
            print(f"Saved combined image: {combined_image_path}")
        except Exception as e:
            print(f"Error saving combined image {combined_image_path}: {e}")
        finally:
            for img in images:
                img.close()

# Main program
if __name__ == "__main__":
    # Define input and output folders
    input_folder = 'input_folder'  # Replace with your input folder path
    output_folder = 'output_folder'  # Replace with your output folder path

    # Run the combine_images function
    combine_images(input_folder, output_folder)
