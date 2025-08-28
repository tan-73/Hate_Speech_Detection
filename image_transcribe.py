import pytesseract
from PIL import Image
import os
from datetime import datetime

def transcribe_image(image_path):
    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img)

        output_folder = os.path.join(os.path.dirname(__file__), "Transcribed")
        os.makedirs(output_folder, exist_ok=True)

        filename = os.path.splitext(os.path.basename(image_path))[0]
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = os.path.join(output_folder, f"{filename}_{timestamp}.txt")

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text)

        return {"status": "success", "output_file": output_path, "text": text}
    except Exception as e:
        return {"status": "error", "message": str(e)}
