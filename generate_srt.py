import whisper
import srt
import torch
from datetime import timedelta

# Limit CPU threads to reduce memory usage on Streamlit Cloud
torch.set_num_threads(1)

try:
    import streamlit as st
    @st.cache_resource
    def load_whisper_model_cached(model_name):
        return whisper.load_model(model_name)
except ImportError:
    st = None

def transcribe(audio_path, model_name="base"):
    if st is not None and st.runtime.exists():
        model = load_whisper_model_cached(model_name)
    else:
        model = whisper.load_model(model_name)
    result = model.transcribe(audio_path)
    return result

def convert_in_srt(transcription_result):
    segments = transcription_result['segments']
    subtitles = []

    for i,seg in enumerate(segments):
        subtitle=srt.Subtitle(
            index=i+1,
            start=timedelta(seconds=seg['start']),
            end=timedelta(seconds=seg['end']),
            content=seg['text'].strip()        
        )
        
        subtitles.append(subtitle)
    return srt.compose(subtitles)


if __name__ == "__main__":
    audio_file="audio/sample_audio.wav"
    result= transcribe(audio_file)

    srt_content =convert_in_srt(result)

    with open("captions/output.srt","w",encoding='utf-8') as f:
        f.write(srt_content)
    
    print("Srt file generated: captions/output.srt.")
