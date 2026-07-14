import os

import cv2
import pytesseract

import re

# Add this line to set the tesseract PATH
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


# List of spam keywords (can be expanded)
SPAM_KEYWORDS = [
    "free", "win", "urgent", "offer", "limited time", "claim", "click here",
    "prize", "congratulations", "exclusive", "winner", "award", "risk-free",
    "limited", "special deal", "download", "secure", "get paid", "money",
    "100% free", "act now", "instant", "opportunity", "guaranteed", "bonus",
    "cash", "selected", "apply now", "no cost", "trial", "discount", "expires"
]


def calculate_spam_score(text):
    text = text.lower()
    spam_score = 0
    for keyword in SPAM_KEYWORDS:
        # Use regex to find whole words only (avoid partial matches)
        matches = re.findall(rf"\b{re.escape(keyword)}\b", text)
        spam_score += len(matches)
    return spam_score


def is_spam(body, threshold=10):
    total_score = calculate_spam_score(body)

    print(f"Spam Score: {total_score}")

    if total_score >= threshold:
        return True

    return False


if __name__ == "__main__":
    # Example 1: Spam Email
    print("\n--- Testing Spam Email ---")

    for m in os.listdir("./mails"):
        img = cv2.imread(f'./mails/{m}')
        text = pytesseract.image_to_string(img)
        print(f"Checking {m}")
        if is_spam(text):
            print("Result: This is SPAM!")
        else:
            print("Result: Not spam.")
        print("-------------------")
