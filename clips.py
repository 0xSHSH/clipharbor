"""Local conversion jobs. Only create new output files."""
import math
from pathlib import Path
import subprocess

MODES = ("Trim MP4", "Mute MP4", "GIF", "Audio only", "Poster PNG")


def job(source, mode, start, length, destination):
    start, length = float(start), float(length)
    if not math.isfinite(start) or not math.isfinite(length) or start < 0 or length <= 0:
        raise ValueError("Choose a non-negative start and positive length.")
    args = ["ffmpeg", "-nostdin", "-loglevel", "error", "-n", "-ss", str(start),
            "-i", str(Path(source).resolve()), "-t", str(length)]
    if mode == "GIF":
        args += ["-vf", "fps=12,scale='min(iw,720)':-2:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse", "-loop", "0"]
    elif mode == "Audio only":
        args += ["-vn", "-c:a", "aac"]
    elif mode == "Poster PNG":
        args += ["-frames:v", "1", "-update", "1"]
    elif mode in MODES[:2]:
        args += ["-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                 "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2", "-movflags", "+faststart"]
        args += ["-an"] if mode == "Mute MP4" else ["-c:a", "aac"]
    else:
        raise ValueError("Unsupported format")
    return args + [str(Path(destination).resolve())]


def export(source, mode, start, length, destination):
    result = subprocess.run(job(source, mode, start, length, destination),
                            capture_output=True, text=True, errors="replace")
    if result.returncode:
        raise ValueError(result.stderr[-350:] or "Export failed")
    if not Path(destination).stat().st_size:
        raise ValueError("Empty export. Check the start time.")
