import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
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

    progress = st.progress(0)
    status = st.empty()

    try:
        with TemporaryDirectory(prefix="subtitle-") as temp_dir:
            workspace = Path(temp_dir)
            extension = Path(uploaded_video.name).suffix.lower()
            video_path = workspace / f"input{extension}"
            video_path.write_bytes(uploaded_video.getbuffer())

            status.info("Extracting audio...")
            audio_path = workspace / "audio.wav"
            extract_audio(str(video_path), str(audio_path))
            progress.progress(25)

            status.info(f"Transcribing audio with Whisper '{model_name}' model...")
            result = transcribe(str(audio_path), model_name=model_name)
            progress.progress(55)

            status.info("Generating subtitle file...")
            srt_text = convert_in_srt(result)
            srt_path = workspace / "captions.srt"
            srt_path.write_text(srt_text, encoding="utf-8")
            progress.progress(75)

            status.info("Burning subtitles into video...")
            ffmpeg_path = shutil.which("ffmpeg") or "ffmpeg"
            output_video = workspace / "captioned_video.mp4"
            burn_subtitles(video_path, srt_path, output_video, ffmpeg_path)
            video_bytes = output_video.read_bytes()

        progress.progress(100)
        status.success("Done!")
        st.success("Caption generation completed.")
        st.download_button("📥 Download SRT", srt_text, file_name="output.srt", mime="application/x-subrip")
        st.download_button(
            "📥 Download Captioned Video", video_bytes, file_name="captioned_video.mp4",
            mime="video/mp4",
        )
        st.video(video_bytes, format="video/mp4")

    except Exception as e:
        progress.empty()
        status.error(f"An error occurred: {e}")
        st.error("Please verify your video file and try again. Using the 'tiny' model is recommended to avoid resource limits.")
