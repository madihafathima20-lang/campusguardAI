
import subprocess
import imageio_ffmpeg

ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()

input_video = "videos/nonfight.avi"
output_video = "videos/nonfight.mp4"

command = [
    ffmpeg_path,
    "-i", input_video,
    "-c:v", "libx264",
    "-pix_fmt", "yuv420p",
    "-c:a", "aac",
    output_video
]

subprocess.run(command, check=True)

print("Video converted successfully!")
print("Output:", output_video)
