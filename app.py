from dotenv import load_dotenv

load_dotenv()

import os

import google.generativeai as genai
import streamlit as st
from PIL import Image

# Configure Gemini API Key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Load Gemini Model
model = genai.GenerativeModel("models/gemini-2.5-flash")






def input_image_details(upload_file):
    if upload_file is not None:
        bytes_data = upload_file.getvalue()

        image_parts = [{
            "mime_type": upload_file.type,
            "data": bytes_data
        }]
        return image_parts
    else:
        return None


def get_gemini_response(system_prompt, image_parts, user_prompt):
    response = model.generate_content([system_prompt, image_parts[0], user_prompt])
    return response.text


st.set_page_config(page_title="Invoice Details Extractor", page_icon="🧾")
st.title("🧾 Invoice Details Extractor WebApp")
st.write("Upload an invoice image and ask any question to extract details using **Gemini LLM + GenAI** ✅")

user_input = st.text_input("Enter your prompt (Example: What is the total amount?)")

upload_file = st.file_uploader("Upload Invoice Image", type=["jpg", "jpeg", "png"])

if upload_file is not None:
    image = Image.open(upload_file)
    st.image(image, caption="Uploaded Invoice Image", use_container_width=True)

submit = st.button("Extract Invoice Details")

system_prompt = """
You are an expert in understanding invoices.
The user will upload an invoice image, and you must answer based on the invoice details.
Extract the correct information clearly.
"""

if submit:
    if upload_file is None:
        st.error("⚠️ Please upload an invoice image first.")
    elif user_input.strip() == "":
        st.error("⚠️ Please enter a prompt/question.")
    else:
        image_data = input_image_details(upload_file)

        with st.spinner("🔍 Extracting details from invoice..."):
            response = get_gemini_response(system_prompt, image_data, user_input)

        st.subheader("✅ Extracted Response:")
        st.write(response)
