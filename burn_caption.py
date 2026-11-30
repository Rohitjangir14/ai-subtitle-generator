
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


def burn_subtitles(video_path, srt_path, output_path, ffmpeg_path):

    video_path = Path(video_path).resolve()
    srt_path = Path(srt_path).resolve()
    output_path = Path(output_path).resolve()
    ffmpeg_executable = Path(ffmpeg_path)
    if ffmpeg_executable.is_file():
        ffmpeg_path = str(ffmpeg_executable.resolve())

    command = [
        ffmpeg_path,
        "-hide_banner",
        "-y",
        "-i",
        str(video_path),
        "-vf",
        "subtitles=captions.srt",
        str(output_path),
    ]

    print("Running command:\n")
    print(" ".join(command))
    print()

    try:
        # Keep arbitrary filenames and drive-letter paths out of FFmpeg's filter expression.
        with TemporaryDirectory(prefix="ffmpeg-subtitles-") as filter_dir:
            shutil.copyfile(srt_path, Path(filter_dir) / "captions.srt")
            subprocess.run(command, cwd=filter_dir, check=True)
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