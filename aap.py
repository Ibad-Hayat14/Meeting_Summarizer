import streamlit as st
import os
from utils.extractor import extract_audio
from utils.transcriber import transcribe_audio
from utils.summarizer import summarize_text

# Set page config
st.set_page_config(page_title="Meeting Summarizer", layout="wide")

st.title("🎥 Meeting Video Summarizer")

# API Key input
if "GROQ_API_KEY" not in os.environ:
    st.error("Please set your GROQ_API_KEY environment variable.")
else:
    uploaded_file = st.file_uploader("Upload a meeting video", type=["mp4", "mov", "mkv"])

    if uploaded_file is not None:
        # Save temp video
        video_path = "temp_video.mp4"
        with open(video_path, "wb") as f:
            f.write(uploaded_file.read())

        st.info("Extracting audio from video...")
        audio_path = extract_audio(video_path)

        st.success("✅ Audio extracted successfully!")

        st.info("Transcribing audio...")
        transcript = transcribe_audio(audio_path)
        st.text_area("📝 Transcript", transcript, height=250)

        st.info("Generating summary...")
        summary = summarize_text(transcript)
        st.subheader(" Meeting Summary")
        st.write(summary)

        # Download option
        st.download_button(
            label="Download Summary as TXT",
            data=summary,
            file_name="meeting_summary.txt",
            mime="text/plain"
        )
