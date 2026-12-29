
import streamlit as st
from groq import Groq
from gtts import gTTS
from io import BytesIO

st.set_page_config(
    page_title="NEXORA AI MASTER STUDIO",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 NEXORA AI MASTER STUDIO")
st.success("Your Personal AI Content Agent")

st.sidebar.title("⚙️ NEXORA SETTINGS")

api_key = st.sidebar.text_input(
    "Groq API Key",
    type="password",
    help="Paste your Groq API Key here"
)

language = st.sidebar.selectbox(
    "Select Language",
    ["Hindi", "English", "Bengali", "Assamese"]
)

menu = st.sidebar.radio(
    "Choose Your Work",
    [
        "Dashboard",
        "AI Chat Assistant",
        "Fact Generator",
        "Video Script Generator",
        "Comedy Story Generator",
        "Motivational Story",
        "YouTube Shorts",
        "Facebook Reels",
        "Title Caption Hashtags",
        "Thumbnail Maker",
        "Content Ideas",
        "Text to Speech",
        "History",
        "About NEXORA"
    ]
)

lang_names = {
    "Hindi": "Hindi",
    "English": "English",
    "Bengali": "Bengali",
    "Assamese": "Assamese"
}

def generate_ai(prompt):
    if not api_key:
        st.error("Please add your Groq API Key in Settings.")
        return None

    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are NEXORA AI, a professional "
                        "content creation assistant. "
                        "Generate original, engaging, "
                        "well-formatted content in "
                        + lang_names[language]
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.8,
            max_tokens=3000
        )

        return response.choices[0].message.content

    except Exception as e:
        st.error(f"Groq API Error: {e}")
        return None


if menu == "Dashboard":
    st.header("Welcome to NEXORA AI!")
    st.write("Your Personal AI Content Assistant")
    st.info(
        "Create AI videos, stories, voiceovers, "
        "social media content and more."
    )

elif menu == "AI Chat Assistant":
    st.header("🤖 AI Chat Assistant")

    question = st.text_area("Ask anything")

    if st.button("Ask AI"):
        if question.strip():
            result = generate_ai(question)
            if result:
                st.markdown(result)

elif menu == "Fact Generator":
    st.header("🧠 Amazing Facts Generator")

    topic = st.selectbox(
        "Choose Topic",
        [
            "Animals", "Science", "Space", "History",
            "Technology", "Human Body", "Nature",
            "Mystery", "Amazing World"
        ]
    )

    number = st.slider("Number of Facts", 1, 20, 5)

    if st.button("Generate Facts"):
        result = generate_ai(
            f"Generate {number} amazing and interesting "
            f"facts about {topic}. Use numbered points. "
            f"Write in {language}."
        )

        if result:
            st.subheader("✨ Your Result")
            st.markdown(result)

elif menu == "Video Script Generator":
    st.header("🎬 AI Video Script Generator")

    topic = st.text_input("Enter Video Topic")

    duration = st.selectbox(
        "Video Duration",
        ["15 Seconds", "30 Seconds", "1 Minute", "3 Minutes"]
    )

    if st.button("Generate Video Script"):
        if topic.strip():
            result = generate_ai(
                f"Create a professional {duration} video script "
                f"about {topic}. Include hook, scenes, "
                f"voiceover, visual prompts and ending. "
                f"Write in {language}."
            )

            if result:
                st.markdown(result)

elif menu == "Comedy Story Generator":
    st.header("😂 Comedy Story Generator")

    topic = st.text_input("Comedy Story Topic")

    if st.button("Generate Comedy"):
        result = generate_ai(
            f"Create a funny original comedy story about "
            f"{topic}. Add dialogue and a funny ending. "
            f"Write in {language}."
        )

        if result:
            st.markdown(result)

elif menu == "Motivational Story":
    st.header("🔥 Motivational Story")

    topic = st.text_input("Enter Motivation Topic")

    if st.button("Generate Story"):
        result = generate_ai(
            f"Create an emotional and inspiring motivational "
            f"story about {topic}, with a powerful ending. "
            f"Write in {language}."
        )

        if result:
            st.markdown(result)

elif menu == "YouTube Shorts":
    st.header("▶️ YouTube Shorts Generator")

    topic = st.text_input("Shorts Topic")

    if st.button("Generate Shorts"):
        result = generate_ai(
            f"Create a viral YouTube Shorts script about "
            f"{topic}. Include hook, voiceover, scenes, "
            f"title and hashtags. Write in {language}."
        )

        if result:
            st.markdown(result)

elif menu == "Facebook Reels":
    st.header("📱 Facebook Reels Generator")

    topic = st.text_input("Reels Topic")

    if st.button("Generate Reels"):
        result = generate_ai(
            f"Create an engaging Facebook Reel script "
            f"about {topic}. Include hook, scenes, "
            f"caption and hashtags. Write in {language}."
        )

        if result:
            st.markdown(result)

elif menu == "Title Caption Hashtags":
    st.header("📝 Social Media Content")

    topic = st.text_area("Enter Post Topic")

    if st.button("Generate Social Content"):
        result = generate_ai(
            f"Create a catchy title, engaging caption, "
            f"and relevant hashtags for {topic}. "
            f"Write in {language}."
        )

        if result:
            st.markdown(result)

elif menu == "Thumbnail Maker":
    st.header("🖼️ Thumbnail Prompt Generator")

    topic = st.text_input("Thumbnail Topic")

    if st.button("Generate Thumbnail Prompt"):
        result = generate_ai(
            f"Create a detailed professional HD thumbnail "
            f"image prompt for {topic}. Include visual "
            f"composition, colors, dramatic lighting "
            f"and headline text. Write in English."
        )

        if result:
            st.code(result)

elif menu == "Content Ideas":
    st.header("💡 Content Ideas Generator")

    topic = st.text_input("Enter Niche or Topic")

    if st.button("Generate Ideas"):
        result = generate_ai(
            f"Generate 20 original viral content ideas "
            f"for {topic}. Include video topics and hooks. "
            f"Write in {language}."
        )

        if result:
            st.markdown(result)

elif menu == "Text to Speech":
    st.header("🎤 NEXORA Voice Studio")

    text = st.text_area("Enter Text for Voice")

    tts_codes = {
        "Hindi": "hi",
        "English": "en",
        "Bengali": "bn",
        "Assamese": "as"
    }

    if st.button("Generate Voice"):
        if text.strip():
            try:
                audio = BytesIO()

                tts = gTTS(
                    text=text,
                    lang=tts_codes[language]
                )

                tts.write_to_fp(audio)
                audio.seek(0)

                st.audio(audio, format="audio/mp3")

                st.download_button(
                    "Download MP3",
                    audio.getvalue(),
                    "nexora_voice.mp3",
                    "audio/mp3"
                )

            except Exception as e:
                st.error(f"Voice Error: {e}")

        else:
            st.warning("Enter text first.")

elif menu == "History":
    st.header("📚 History")
    st.info("Your current session history will appear here.")

elif menu == "About NEXORA":
    st.header("About NEXORA AI")
    st.write("Created by Suman Ree")
    st.write("Your Personal AI Master Studio")

st.divider()
st.caption("NEXORA AI | MASTER AGENT")
