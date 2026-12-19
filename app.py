

import streamlit as st
from huggingface_hub import InferenceClient

st.set_page_config(
    page_title="Text to Image Generator",
    page_icon="🎨"
)

st.title("🎨 Text to Image Generator")
st.write("Convert your text into beautiful AI images!")

prompt = st.text_area(
    "Enter your image description:",
    placeholder="A beautiful sunset over the mountains..."
)

if st.button("Generate Image"):
    if prompt:
        st.info("Your prompt is ready!")
        st.write("Prompt:", prompt)
    else:
        st.warning("Please enter a prompt.")
