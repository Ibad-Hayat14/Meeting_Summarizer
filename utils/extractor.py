from moviepy.video.io.VideoFileClip import VideoFileClip

def extract_audio(video_path, audio_path="data/output_audio.mp3"):
    clip = VideoFileClip(video_path)
    clip.audio.write_audiofile(audio_path)
    return audio_path
