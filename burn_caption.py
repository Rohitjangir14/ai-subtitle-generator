
import subprocess
import os
import shutil


def burn_subtitles(video_path, srt_path, output_path, ffmpeg_path):

    # FFmpeg's subtitles filter requires backslashes to be forward slashes,
    # and any drive letter colon (e.g. C:) to be escaped as C\:.
    srt_path_fixed = srt_path.replace('\\', '/')
    if ':' in srt_path_fixed:
        srt_path_fixed = srt_path_fixed.replace(':', '\\:')
    
    # Escape single quotes in path if any
    srt_path_fixed = srt_path_fixed.replace("'", r"\'")

    command = [
        ffmpeg_path,
        "-y",
        "-i",
        video_path,
        "-vf",
        f"subtitles='{srt_path_fixed}'",
        output_path,
    ]

    print("Running command:\n")
    print(" ".join(command))
    print()

    try:
        subprocess.run(command, check=True)
        print("\nSubtitle burned successfully!")

    except subprocess.CalledProcessError as e:
        print(f"\nFFmpeg failed ({e.returncode})")
        raise e


if __name__ == "__main__":

    ffmpeg_path = shutil.which("ffmpeg") or "ffmpeg"

    video_file = r"video\index.mp4"
    srt_file = "captions/output.srt"

    output_video = r"video\output_video.mp4"

    burn_subtitles(
        video_file,
        srt_file,
        output_video,
        ffmpeg_path,
    )