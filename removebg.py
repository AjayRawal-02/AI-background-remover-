import streamlit as st
import os
from PIL import Image
from rembg import remove
import io

st.title("Remove Background from Image")

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"],
    key="file_uploader"
)

if uploaded_file:
    img = Image.open(uploaded_file)
    st.image(img, caption="Original Image", use_column_width=True)

    if st.button("Remove Background"):
        with st.spinner("Removing background..."):
            output = remove(img)
            st.image(output, caption="Image with Background Removed", use_column_width=True)

            # Convert output image to bytes
            buf = io.BytesIO()
            output.save(buf, format="PNG")
            byte_im = buf.getvalue()

            # Download button
            st.download_button(
                label="Download Image",
                data=byte_im,
                file_name="removed_background.png",
                mime="image/png"
            )
