import fitz
import os

OUTPUT_DIR = "extracted_images"

def convert_pdf_to_images(pdf_path):

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    doc = fitz.open(pdf_path)

    image_paths = []

    for page_num in range(len(doc)):

        page = doc.load_page(page_num)

        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))

        image_path = f"{OUTPUT_DIR}/page_{page_num}.png"

        pix.save(image_path)

        image_paths.append(image_path)

    return image_paths