
import streamlit as st

st.set_page_config(
    page_title="NEXORA AI AGENT",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 NEXORA AI AGENT")
st.subheader("Your Personal AI Content Studio")
st.success("Welcome Suman! Your AI Agent is ready.")

st.divider()

story = st.text_area(
    "✍️ Apni video ki story likho",
    placeholder="Example: Kekda bazaar mein reporter ban gaya..."
)

col1, col2 = st.columns(2)

with col1:
    language = st.selectbox(
        "Video Language",
        ["Hindi", "Bengali", "Assamese", "English"]
    )

with col2:
    duration = st.selectbox(
        "Video Duration",
        ["15 Seconds", "30 Seconds", "1 Minute", "3 Minutes"]
    )

style = st.selectbox(
    "Video Style",
    ["Comedy", "Facts", "Motivation", "News", "Devotional"]
)

if st.button("🚀 CREATE MY CONTENT PLAN", type="primary"):
    if story.strip():

        st.header("🎬 Your Content Plan")

        st.subheader("1. Video Story")
        st.write(story)

        st.subheader("2. Video Settings")
        st.write(f"Language: {language}")
        st.write(f"Duration: {duration}")
        st.write(f"Style: {style}")
        st.write("Format: Vertical 9:16")

        st.subheader("3. Voice-over Script")
        st.write(story)

        st.subheader("4. AI Video Prompt")
        st.write(
            f"Create a {style} video in {language}, "
            f"vertical 9:16 format. Story: {story}"
        )

        st.subheader("5. Facebook Caption")
        st.write(story)

        st.subheader("6. Hashtags")
        st.write("#NEXORAAI #FacebookReels #AIContent")

        st.success("Your content plan is ready!")

        st.download_button(
            "📥 Download Content Plan",
            data=f"""
NEXORA AI CONTENT PLAN

Story: {story}
Language: {language}
Duration: {duration}
Style: {style}
Format: 9:16

AI Video Prompt:
Create a {style} video in {language}.
Story: {story}

Facebook Hashtags:
#NEXORAAI #FacebookReels #AIContent
""",
            file_name="nexora_content_plan.txt"
        )

    else:
        st.warning("Please enter your video story first.")

st.divider()
st.caption("NEXORA AI | Created for Suman Ree")
