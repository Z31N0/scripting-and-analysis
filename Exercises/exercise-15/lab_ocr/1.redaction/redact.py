import cv2
import pytesseract
import re
from PIL import Image, ImageDraw

# Configure Tesseract (Windows path - adjust for other OS)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def load_image(path):
    """Load and convert image to PIL format"""
    return Image.fromarray(cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB))

def should_redact(text, in_recommendation=False):
    """Check if text matches redaction rules"""
    text_lower = text.lower()
    rules = [
        text.startswith("A:"),  # Agent prefix
        re.search(r'\b(street|road|ave|st\.|city|country)\b', text_lower),  # Address
        re.search(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', text),  # IP address
        re.search(r'\$\d+|\d+\s?(USD|EUR|€|£)', text),  # Money
        text.upper() in {"CIA", "SEA"},  # Agencies
        in_recommendation and text not in {"Disavow", "Redirect", "Counter-Flag"}
    ]
    return any(rules)

def redact_image(img_path, output_path='redacted.png'):
    """Main redaction function"""
    img = load_image(img_path)
    draw = ImageDraw.Draw(img)
    ocr_data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)

    in_recommendation = False

    for i, text in enumerate(ocr_data['text']):
        if not text.strip():
            continue

        if text.lower() == "recommendation":
            in_recommendation = True

        if should_redact(text, in_recommendation):
            x, y, w, h = (ocr_data[k][i] for k in ['left', 'top', 'width', 'height'])
            draw.rectangle([(x, y), (x + w, y + h)], fill="black")

    img.save(output_path)
    return img

# Execute
if __name__ == "__main__":
    redacted_img = redact_image('redact_img.png')
    redacted_img.show()