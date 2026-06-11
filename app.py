import base64
import io
import os
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="Mandala Art Generator - Nudge Workshop", page_icon="🌀", layout="centered")

st.title("🌀 Mandala Art Generator - Nudge Workshop")
st.caption("Enter one word for inspiration and generate a clean black-and-white mandala image you can print.")

st.info(
    "Tip: Use simple words like 'calm', 'forest', 'ocean', 'sunrise', or 'balance'. "
    "The image model will create a high-contrast mandala style suitable for printing."
)

api_key = st.text_input("OpenAI API key", type="password", help="Your key is used only in this session.")

inspiration = st.text_input("Inspiration word", placeholder="Example: calm")
quality = st.selectbox("Image quality", ["high", "standard"], index=0)
size = st.selectbox("Output size", ["1024x1024", "1536x1536"], index=0)

if st.button("Generate Mandala Art", type="primary", disabled=not api_key or not inspiration.strip()):
    if not api_key:
        st.warning("Please enter your OpenAI API key.")
    elif not inspiration.strip():
        st.warning("Please enter one inspiration word.")
    else:
        try:
            client = OpenAI(api_key=api_key)

            prompt = (
                f"Create a high-quality black-and-white mandala art image inspired by the word '{inspiration.strip()}'. "
                "The design should be symmetrical, elegant, and printable. Use only black lines and white background. "
                "Avoid text, logos, and any color. Keep the composition detailed, balanced, and suitable for a clean printout."
            )

            with st.spinner("Generating your mandala image..."):
                result = client.images.generate(
                    model="gpt-image-1",
                    prompt=prompt,
                    size=size,
                    quality=quality,
                    response_format="b64_json",
                )

            image_bytes = base64.b64decode(result.data[0].b64_json)
            image_file = io.BytesIO(image_bytes)

            st.success("Mandala generated successfully.")
            st.image(image_file, caption=f"Inspired by: {inspiration.strip()}", use_container_width=True)

            st.download_button(
                label="Download PNG",
                data=image_bytes,
                file_name=f"mandala_{inspiration.strip().lower().replace(' ', '_')}.png",
                mime="image/png",
            )

        except Exception as exc:
            st.error(f"Generation failed: {exc}")
            st.caption("If the model is unavailable, check your API key, billing status, and model access.")

st.markdown("---")
st.caption("Built with Streamlit + OpenAI image generation. For best results, keep the inspiration word short and vivid.")
