# # ocr_basic.py
# import os
# from pdf2image import convert_from_path
# import pytesseract
# from PIL import Image
# from loguru import logger

# INPUT_PDF = "data/input/Curriculo-Vinicius-Moreira.pdf"
# OUTPUT_TXT = "data/output/exemplo_txt.txt"
# POPPLER_PATH = None

# os.makedirs("data/output", exist_ok=True)

# def pdf_to_images(pdf_path):
#     logger.info(f"Convertendo PDF para imagens: {pdf_path}")
#     if POPPLER_PATH:
#         images = convert_from_path(pdf_path, poppler_path=POPPLER_PATH)
#     else:
#         images = convert_from_path(pdf_path)
#     logger.info(f"Páginas convertidas: {len(images)}")
#     return images

# def images_to_text(images):
#     texts = []
#     for i, img in enumerate(images):
#         logger.info(f"Rodando OCR na página {i+1}")
#         text = pytesseract.image_to_string(img, lang='por+eng')
#         texts.append(text)
#     return "\n\n".join(texts)

# def main():
#     images = pdf_to_images(INPUT_PDF)
#     text = images_to_text(images)
#     with open(OUTPUT_TXT, "w", encoding="utf-8") as f:
#         f.write(text)
#     logger.success(f"Texto extraído salvo em: {OUTPUT_TXT}")

# if __name__ == "__main__":
#     main()
