
import streamlit as st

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
    st.header("Welcome Suman Ree!")
    st.write("Your personal AI content assistant.")
    st.info("Create videos, scripts, thumbnails and social posts.")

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
    text = st.text_area("Enter voice-over text")
    voice = st.selectbox("Voice", ["Male", "Female"])
    if st.button("Prepare Voice Script"):
        st.write(text)
        st.success(f"{voice} voice script ready.")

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
    st.write("Created for Suman Ree.")
    st.write("Personal AI Content Agent")

st.divider()
st.caption("NEXORA AI | Master Agent")
