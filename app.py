import os
import shutil
import streamlit as st

from extract_audio import extract_audio
from generate_srt import transcribe, convert_in_srt
from burn_caption import burn_subtitles

st.set_page_config(
    page_title="AI Video Caption Generator",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 AI Video Caption Generator")

st.write(
    "Upload a video and automatically generate subtitles using OpenAI Whisper."
)

uploaded_video = st.file_uploader(
    "Upload Video",
    type=["mp4", "mov", "avi", "mkv"]
)

model_name = st.selectbox(
    "Whisper Model (tiny is recommended for fast & low-memory environments)",
    ["tiny", "base"],
    index=0
)

generate = st.button("🚀 Generate Captions")

if generate and uploaded_video:

    os.makedirs("video", exist_ok=True)
    os.makedirs("audio", exist_ok=True)
    os.makedirs("captions", exist_ok=True)

    video_path = os.path.join("video", uploaded_video.name)

    with open(video_path, "wb") as f:
        f.write(uploaded_video.getbuffer())

    progress = st.progress(0)
    status = st.empty()

    try:
        status.info("Extracting audio...")
        audio_path = "audio/sample_audio.wav"
        extract_audio(video_path, audio_path)
        progress.progress(25)

        status.info(f"Transcribing audio with Whisper '{model_name}' model...")
        result = transcribe(audio_path, model_name=model_name)
        progress.progress(55)

        status.info("Generating subtitle file...")
        srt_text = convert_in_srt(result)

        srt_path = "captions/output.srt"

        with open(srt_path, "w", encoding="utf-8") as f:
            f.write(srt_text)

        progress.progress(75)

        status.info("Burning subtitles into video...")

        ffmpeg_path = shutil.which("ffmpeg") or "ffmpeg"
        output_video = "video/output_video.mp4"

        burn_subtitles(
            video_path,
            srt_path,
            output_video,
            ffmpeg_path
        )

        progress.progress(100)
        status.success("Done!")
        st.success("Caption generation completed.")

        with open(srt_path, "rb") as file:
            st.download_button(
                "📥 Download SRT",
                file,
                file_name="output.srt"
            )

        with open(output_video, "rb") as file:
            st.download_button(
                "📥 Download Captioned Video",
                file,
                file_name="captioned_video.mp4"
            )

        st.video(output_video)

    except Exception as e:
        progress.empty()
        status.error(f"An error occurred: {e}")
        st.error("Please verify your video file and try again. Using the 'tiny' model is recommended to avoid resource limits.")