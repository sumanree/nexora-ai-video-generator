 
import streamlit as st

st.set_page_config(
    page_title="NEXORA AI",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 NEXORA AI VIDEO STUDIO")
st.success("Welcome to Your Personal AI Video Studio!")

st.subheader("Create Your Own AI Videos")

story = st.text_area(
    "✍️ Apni video ki story likho",
    placeholder="Example: Ek kekda bazaar mein reporter ban gaya..."
)

language = st.selectbox(
    "Video Language",
    ["Hindi", "English", "Bengali", "Assamese"]
)

duration = st.selectbox(
    "Video Duration",
    ["30 Seconds", "1 Minute", "3 Minutes", "5 Minutes"]
)

if st.button("Generate Video Idea"):
    if story:
        st.subheader("Your Video Story")
        st.write(story)
        st.info("Your video idea is ready!")
    else:
        st.warning("Please enter your story first.")
