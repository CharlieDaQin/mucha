import os
import requests
from moviepy import *
# from moviepy.video.io.VideoFileClip import VideoFileClip
# from moviepy.video.VideoClip import TextClip, ImageClip, ColorClip
# from moviepy.video.compositing.concatenate import concatenate_videoclips
# from moviepy.audio.io.AudioFileClip import AudioFileClip
# from moviepy.video.fx import Resize

AUDIO_URL = "https://minimax-algeng-chat-tts.oss-cn-wulanchabu.aliyuncs.com/audio%2Feffect%2F05824ba96cdaafaf0ad62d466cf7885f.mp3?Expires=1765042731&OSSAccessKeyId=LTAI5tGLnRTkBjLuYPjNcKQ8&Signature=%2FJU%2BrFCScK5BlNWbZ6r%2FUIVjOlQ%3D"
AUDIO_PATH = "assets/audio/mucha_kids_intro.mp3"
VIDEO_PATH = "assets/video/mucha_kids_intro.mp4"

IMAGES = [
    "assets/images/Alfons_Mucha_-_1894_-_Gismonda.jpg",
    "assets/images/Mucha_Reverie.jpg",
    "assets/images/Alphonse_Mucha_-_Zodiac.jpg",
    "assets/images/Mucha_Dance_1898.jpg",
    "assets/images/Mucha_Kouzlo_slova_Slovanska_epopej_Praha_6265.JPG",
    "assets/images/12_mucha_documentsdecoratifs_1901.jpg"
]

def download_audio():
    print(f"Downloading audio to {AUDIO_PATH}...")
    try:
        r = requests.get(AUDIO_URL)
        if r.status_code == 200:
            with open(AUDIO_PATH, "wb") as f:
                f.write(r.content)
            return True
    except Exception as e:
        print(f"Error downloading audio: {e}")
    return False

def create_video():
    if not os.path.exists(AUDIO_PATH):
        if not download_audio():
            return

    audio = AudioFileClip(AUDIO_PATH)
    duration = audio.duration
    
    # Calculate duration per image
    # We have len(IMAGES) images.
    # We want them to span the audio duration.
    img_duration = duration / len(IMAGES)
    
    clips = []
    
    # Screen size
    w, h = 1280, 720
    
    for i, img_path in enumerate(IMAGES):
        if not os.path.exists(img_path):
            print(f"Warning: Image not found {img_path}")
            continue
            
        # Create ImageClip
        img = ImageClip(img_path).with_duration(img_duration)
        
        # Resize to cover the screen (zoom to fill)
        # First resize to be at least w or h
        img_w, img_h = img.size
        ratio = max(w/img_w, h/img_h)
        new_width = int(img_w * ratio * 1.2)
        img = img.resized(width=new_width) # Start slightly larger
        
        # Add Zoom Effect (Ken Burns)
        # We will simply resize it dynamically from 1.0 to 1.1 over its duration
        # Note: In moviepy v2, dynamic resize might be tricky if not using vfx
        # Let's try a simple approach: just a static zoom for now, or use a simple transformation if possible.
        # To avoid complexity with v2 API changes, we will keep it static but crossfade.
        
        # Center it
        img = img.with_position("center")
        
        clips.append(img)
        
    # Concatenate with crossfade
    # crossfadein/out methods might be available on clips
    
    # Simple concatenation first
    video = concatenate_videoclips(clips, method="compose")
    
    # Set audio
    video = video.with_audio(audio)
    
    # Write file
    print(f"Writing video to {VIDEO_PATH}...")
    video.write_videofile(VIDEO_PATH, fps=24, codec="libx264", audio_codec="aac")
    print("Done!")

if __name__ == "__main__":
    create_video()
