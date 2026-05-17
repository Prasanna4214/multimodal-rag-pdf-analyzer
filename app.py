import streamlit as st
import fitz
import os
import ollama
from PIL import Image

# Page Config
st.set_page_config(
    page_title="Multimodal PDF Analyzer",
    layout="wide"
)

# Title
st.title("🤖 Multimodal RAG PDF Analyzer")
st.write("Upload PDFs or Images and chat with AI")

# Create folders
if not os.path.exists("uploads"):
    os.makedirs("uploads")

if not os.path.exists("extracted_images"):
    os.makedirs("extracted_images")

# File Upload
uploaded_file = st.file_uploader(
    "Upload PDF or Image",
    type=["pdf", "png", "jpg", "jpeg"]
)

# Extract Images from PDF
def extract_images_from_pdf(pdf_path):

    pdf = fitz.open(pdf_path)

    image_paths = []

    for page_index in range(len(pdf)):

        page = pdf[page_index]

        images = page.get_images(full=True)

        for image_index, img in enumerate(images):

            xref = img[0]

            base_image = pdf.extract_image(xref)

            image_bytes = base_image["image"]
            image_ext = base_image["ext"]

            image_path = f"extracted_images/page_{page_index+1}_{image_index}.{image_ext}"

            with open(image_path, "wb") as f:
                f.write(image_bytes)

            image_paths.append(image_path)

    return image_paths

# Analyze Image using Ollama
def analyze_image(image_path, question):

    response = ollama.chat(
        model='moondream',
        messages=[
            {
                'role': 'user',
                'content': question,
                'images': [image_path]
            }
        ]
    )

    return response['message']['content']

# Main Logic
if uploaded_file:

    # Save uploaded file
    file_path = os.path.join("uploads", uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("File Uploaded Successfully")

    # Ask Question
    user_question = st.text_input(
        "Ask something about the uploaded file",
        placeholder="Explain this architecture diagram"
    )

    if user_question:

        # PDF Processing
        if uploaded_file.type == "application/pdf":

            st.info("Extracting images from PDF...")

            image_paths = extract_images_from_pdf(file_path)

            if len(image_paths) == 0:
                st.warning("No images found inside PDF")

            for img in image_paths:

                st.image(img, width=500)

                with st.spinner("Analyzing diagram..."):

                    result = analyze_image(
                        img,
                        user_question
                    )

                st.markdown("### AI Response")
                st.write(result)

        # Image Processing
        else:

            st.image(file_path, width=500)

            with st.spinner("Analyzing image..."):

                result = analyze_image(
                    file_path,
                    user_question
                )

            st.markdown("### AI Response")
            st.write(result)