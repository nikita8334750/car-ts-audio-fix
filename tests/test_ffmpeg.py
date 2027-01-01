import shutil
import subprocess
import sys

import pytest


@pytest.mark.skipif(not (shutil.which("ffmpeg") and shutil.which("ffprobe")), reason="FFmpeg required")
def test_transcode(tmp_path):
    source = tmp_path / "sample.mkv"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "lavfi", "-i",
                    "color=size=160x120:duration=1", "-f", "lavfi", "-i",
                    "anullsrc=r=48000:cl=stereo", "-t", "1", "-c:v", "mpeg2video",
                    "-c:a", "aac", str(source)], check=True)
    subprocess.run([sys.executable, "-m", "car_ts_audio_fix", str(source),
                    "--outdir", str(tmp_path)], check=True)
    target, = tmp_path.glob("*.ts")
    codecs = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
                                      "stream=codec_name", str(target)])
    assert b"mp2" in codecs and b"mpeg2video" in codecs
