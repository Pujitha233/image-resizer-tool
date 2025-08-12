import os
from PIL import Image

# Folder containing images
input_folder = "images_input"
output_folder = "images_resized"

# Desired size (width, height)
new_size = (800, 600)

# Create output folder if not exists
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Loop through files in input folder
for filename in os.listdir(input_folder):
    if filename.lower().endswith((".png", ".jpg", ".jpeg")):
        img_path = os.path.join(input_folder, filename)
        img = Image.open(img_path)

        # Resize image
        img_resized = img.resize(new_size)

        # Save resized image
        output_path = os.path.join(output_folder, filename)
        img_resized.save(output_path)

        print(f"Resized and saved: {output_path}")

print("✅ All images resized successfully!")
