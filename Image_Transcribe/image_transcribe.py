import sys
import pytesseract
from PIL import Image
import os
from datetime import datetime

def transcribe_image(image_path):
    try:
        # Load image
        img = Image.open(image_path)

        # Extract text with pytesseract
        text = pytesseract.image_to_string(img)

        # Save in shared Transcribed folder
        output_folder = os.path.join(os.path.dirname(os.path.dirname(__file__)), "Transcribed")
        os.makedirs(output_folder, exist_ok=True)

        filename = os.path.splitext(os.path.basename(image_path))[0]
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = os.path.join(output_folder, f"{filename}_{timestamp}.txt")

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text)

        print(f"OCR text saved at {output_path}")
    except Exception as e:
        print({"error": f"OCR failed: {str(e)}"})

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python image.py <image_path>")
    else:
        image_path = sys.argv[1]
        transcribe_image(image_path)
