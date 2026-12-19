
import streamlit as st
from gtts import gTTS
from io import BytesIO

st.set_page_config(
    page_title="NEXORA AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 NEXORA AI - MASTER AGENT")
st.success("Your Personal AI Studio")

st.sidebar.title("NEXORA MENU")

menu = st.sidebar.radio(
    "Choose Your Work",
    ["Dashboard", "Video Maker", "Voice Over",
     "Thumbnail Maker", "Social Media", "About"]
)

if menu == "Dashboard":
    st.header("Welcome to NEXORA AI!")
    st.write("Your personal AI content assistant.")
    st.info("Create videos, voice scripts, thumbnails and social posts.")

elif menu == "Video Maker":
    st.header("🎬 AI Video Maker")
    story = st.text_area("Enter your video story")
    language = st.selectbox(
        "Language", ["Hindi", "Bengali", "Assamese", "English"]
    )
    duration = st.selectbox(
        "Duration", ["15 Seconds", "30 Seconds", "1 Minute", "5 Minutes"]
    )

    if st.button("Create Video Plan"):
        if story.strip():
            st.subheader("Scene Planner")
            st.write("Scene 1: Introduction")
            st.write("Scene 2: Main action")
            st.write("Scene 3: Funny or emotional moment")
            st.write("Scene 4: Ending")
            st.subheader("Voice Over")
            st.write(story)
            st.subheader("AI Video Prompt")
            st.code(
                f"Create a {duration} {language} video. "
                f"Vertical 9:16. Story: {story}"
            )
        else:
            st.warning("Please enter your story.")

elif menu == "Voice Over":
    st.header("🎤 Voice Over Studio")

    voice_text = st.text_area("Enter voice-over text")

    language = st.selectbox(
        "Select Language",
        ["Hindi", "English", "Bengali", "Assamese"]
    )

    language_codes = {
        "Hindi": "hi",
        "English": "en",
        "Bengali": "bn",
        "Assamese": "as"
    }

    if st.button("🎤 Generate Voice"):
        if voice_text.strip():
            try:
                audio = BytesIO()
                tts = gTTS(
                    text=voice_text,
                    lang=language_codes[language]
                )
                tts.write_to_fp(audio)
                audio.seek(0)

                st.success("Voice generated!")
                st.audio(audio, format="audio/mp3")

                st.download_button(
                    "⬇️ Download Voice",
                    data=audio.getvalue(),
                    file_name="nexora_voice.mp3",
                    mime="audio/mp3"
                )

            except Exception as e:
                st.error(f"Voice error: {e}")
        else:
            st.warning("Pehle voice-over text likho.")

elif menu == "Thumbnail Maker":
    st.header("🖼️ Thumbnail Studio")
    title = st.text_input("Thumbnail headline")
    if st.button("Create Thumbnail Prompt"):
        st.code(
            f"Create a vertical 9:16 HD Facebook Reel thumbnail "
            f"with bold headline: {title}"
        )

elif menu == "Social Media":
    st.header("📱 Social Media Studio")
    caption = st.text_area("Enter your post topic")
    if st.button("Prepare Social Post"):
        st.write(caption)
        st.write("#NEXORAAI #FacebookReels #YouTubeShorts")

elif menu == "About":
    st.header("About NEXORA AI")
    st.write("Created for your personal content workflow.")
    st.write("Personal AI Content Agent")

st.divider()
st.caption("NEXORA AI | Master Agent")
