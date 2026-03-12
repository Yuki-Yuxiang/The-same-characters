from pathlib import Path

import pytesseract
from PIL import Image


class OCRService:
    def read_text(self, image_path: Path) -> str:
        image = Image.open(image_path)
        # chi_sim requires local tesseract language data
        return pytesseract.image_to_string(image, lang="chi_sim")
