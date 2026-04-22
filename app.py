import streamlit as st
import os
from utils import transcribe_audio, generate_mom

st.set_page_config(page_title="EchoMinutes AI", layout="wide")

st.title("EchoMinutes AI - Offline Minutes of Meeting Generator")

uploaded_file = st.file_uploader(
    "Upload Meeting Audio",
    type=["wav", "mp3"]
)

if uploaded_file:
    # Save file locally
    file_path = "temp_audio.wav"
    with open(file_path, "wb") as f:
        f.write(uploaded_file.read())

    st.info("⏳ Transcribing audio...")

    transcript = transcribe_audio(file_path)

    st.subheader("📜 Transcript")
    st.write(transcript)

    st.info("🧠 Generating Minutes of Meeting...")

    mom = generate_mom(transcript)

    st.subheader("📝 Minutes of Meeting")
    st.write(mom)

    # Save option
    if st.button("💾 Save MoM"):
        with open("meeting_notes.txt", "w") as f:
            f.write(mom)
        st.success("Saved as meeting_notes.txt")

    # Cleanup
    os.remove(file_path)