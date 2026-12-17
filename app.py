
import streamlit as st

st.set_page_config(page_title="RGB Color Mixer", layout="centered")

st.title("🎨 RGB Color Mixer")

# RGB Sliders
r = st.slider("Red", 0, 255, 0)
g = st.slider("Green", 0, 255, 0)
b = st.slider("Blue", 0, 255, 0)

# Generate Color
if st.button("Color"):
    color = f"#{r:02x}{g:02x}{b:02x}"

    st.markdown(
        f"""
        <div style="
            background-color: {color};
            height: 150px;
            border-radius: 10px;
            border: 2px solid black;
        "></div>
        """,
        unsafe_allow_html=True
    )

    st.success(f"RGB Color: {color}")

    st.write(f"Red: {r}, Green: {g}, Blue: {b}")
