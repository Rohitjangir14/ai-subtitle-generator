
import subprocess
import os


def burn_subtitles(video_path, srt_path, output_path, ffmpeg_path):

    command = [
        ffmpeg_path,
        "-y",
        "-i",
        video_path,
        "-vf",
        f"subtitles='{srt_path}'",
        output_path,
    ]

    print("Running command:\n")
    print(" ".join(command))
    print()

    try:
        subprocess.run(command, check=True)
        print("\n✅ Subtitle burned successfully!")

    except subprocess.CalledProcessError as e:
        print(f"\n❌ FFmpeg failed ({e.returncode})")


if __name__ == "__main__":

    ffmpeg_path = r"C:\ffmpeg-2026-07-06-git-c6498178bb-essentials_build\bin\ffmpeg.exe"

    video_file = r"video\index.mp4"
    srt_file = "captions/output.srt"

    output_video = r"video\output_video.mp4"

    burn_subtitles(
        video_file,
        srt_file,
        output_video,
        ffmpeg_path,
    )