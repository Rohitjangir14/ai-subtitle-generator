# AI Subtitle Generator

A Streamlit app that turns a video into timestamped subtitles. It exports an SRT file and an MP4 with the subtitles burned in.

## Run locally

Install Python and FFmpeg. Ensure `ffmpeg` is on your PATH and supports the `subtitles` filter.

```sh
python -m pip install -r requirements.txt streamlit
python -m streamlit run app.py
```

Upload an MP4, MOV, AVI, or MKV file, select Whisper Tiny or Base, and choose **Generate Captions**. The first run may download the model weights. A short clip and Tiny are a good starting point for a CPU-only machine.

## How it works

1. [app.py](app.py) receives the upload, reports progress, and exposes download buttons.
2. [extract_audio.py](extract_audio.py) uses MoviePy to extract a WAV file.
3. [generate_srt.py](generate_srt.py) runs OpenAI Whisper and converts its timestamped segments to SubRip using `srt`.
4. [burn_caption.py](burn_caption.py) calls FFmpeg with the subtitle filter to render the captioned MP4.

The application caches Whisper models in Streamlit and limits PyTorch CPU threads. It writes intermediate files and exports to fixed working paths. Run one job at a time per working directory.
