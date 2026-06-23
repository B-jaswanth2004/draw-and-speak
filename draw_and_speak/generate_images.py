from PIL import Image, ImageDraw, ImageFont
import os

# Create a folder to save the images
if not os.path.exists('letters_images'):
    os.mkdir('letters_images')

# Letters to generate images for
letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
image_size = (64, 64)  # Image size

# Use a font that works on most systems
try:
    font = ImageFont.truetype("arial.ttf", 40)  # Use arial font if available
except IOError:
    print("Arial font not found, using default font.")
    font = ImageFont.load_default()  # Fallback to default font if Arial is unavailable

# Test drawing each letter
for letter in letters:
    # Create a blank white image
    img = Image.new('L', image_size, color=255)  # 'L' mode for grayscale
    draw = ImageDraw.Draw(img)

    # Print out the current letter for debugging
    print(f"Drawing letter: {letter}")
    
    # Calculate the text size manually using textbbox
    text_bbox = draw.textbbox((0, 0), letter, font=font)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]

    # Center the text on the image
    position = ((image_size[0] - text_width) // 2, (image_size[1] - text_height) // 2)
    draw.text(position, letter, fill=0, font=font)

    # Save the image to a file
    img.save(f'letters_images/{letter}.png')

    # Optional: print width and height of the letter
    print(f"Text width: {text_width}, Text height: {text_height}")

print("Images for A-Z letters have been created.")
