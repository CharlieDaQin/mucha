import os
import requests
from moviepy import *
# from moviepy.video.io.VideoFileClip import VideoFileClip # Imported by *
# from moviepy.video.VideoClip import TextClip, ImageClip # Imported by *
# from moviepy.video.compositing.concatenate import concatenate_videoclips # Imported by *
# from moviepy.audio.io.AudioFileClip import AudioFileClip # Imported by *

AUDIO_URLS = {
    "tour_intro.mp3": "https://minimax-algeng-chat-tts.oss-cn-wulanchabu.aliyuncs.com/audio%2Feffect%2F0582456a65be101f1834bd9ac0df31aa.mp3?Expires=1765041132&OSSAccessKeyId=LTAI5tGLnRTkBjLuYPjNcKQ8&Signature=04ME9t2seFw%2BMkk%2FsPz4YlzJ4k8%3D",
    "tour_stop_1.mp3": "https://minimax-algeng-chat-tts.oss-cn-wulanchabu.aliyuncs.com/audio%2Feffect%2F058245af7af55911f3a6fbfa194cd19a.mp3?Expires=1765041201&OSSAccessKeyId=LTAI5tGLnRTkBjLuYPjNcKQ8&Signature=ViRHq0sYPBzII8iSnvt6xhkkWVg%3D",
    "tour_stop_2.mp3": "https://minimax-algeng-chat-tts.oss-cn-wulanchabu.aliyuncs.com/audio%2Feffect%2F0582464968b4398272e4e12e5b634ee7.mp3?Expires=1765041355&OSSAccessKeyId=LTAI5tGLnRTkBjLuYPjNcKQ8&Signature=smZPWCzL8gOibhJZoB1R%2F%2BxaUKQ%3D",
    "tour_stop_3.mp3": "https://minimax-algeng-chat-tts.oss-cn-wulanchabu.aliyuncs.com/audio%2Feffect%2F0582465eca54c9f7ee1dfea9ac96cd22.mp3?Expires=1765041376&OSSAccessKeyId=LTAI5tGLnRTkBjLuYPjNcKQ8&Signature=J0iaGwEAJNeJUcjzvaekDECOuUQ%3D",
    "tour_stop_4.mp3": "https://minimax-algeng-chat-tts.oss-cn-wulanchabu.aliyuncs.com/audio%2Feffect%2F05824666d668c97370861c4da234cc2e.mp3?Expires=1765041384&OSSAccessKeyId=LTAI5tGLnRTkBjLuYPjNcKQ8&Signature=reftCV6%2FDcUUjZOV3nZPNH8Ak7I%3D",
    "tour_stop_5.mp3": "https://minimax-algeng-chat-tts.oss-cn-wulanchabu.aliyuncs.com/audio%2Feffect%2F0582466d47e39b65daeea3fd9de471ba.mp3?Expires=1765041391&OSSAccessKeyId=LTAI5tGLnRTkBjLuYPjNcKQ8&Signature=xlJ4OGH8%2BEestCQttpmZ2tBY3Ok%3D",
    "tour_stop_6.mp3": "https://minimax-algeng-chat-tts.oss-cn-wulanchabu.aliyuncs.com/audio%2Feffect%2F058246757ff2ef5d4fde4fe33392c174.mp3?Expires=1765041399&OSSAccessKeyId=LTAI5tGLnRTkBjLuYPjNcKQ8&Signature=4dyqYBAuERIOXgs1fuVzX73hgOI%3D"
}

def download_audio():
    if not os.path.exists("assets/audio"):
        os.makedirs("assets/audio")
        
    for filename, url in AUDIO_URLS.items():
        local_path = f"assets/audio/{filename}"
        print(f"Downloading {filename}...")
        try:
            r = requests.get(url)
            if r.status_code == 200:
                with open(local_path, "wb") as f:
                    f.write(r.content)
            else:
                print(f"Failed to download {filename}: {r.status_code}")
        except Exception as e:
            print(f"Error downloading {filename}: {e}")

def generate_video():
    print("Generating video...")
    audio_path = "assets/audio/tour_intro.mp3"
    if not os.path.exists(audio_path):
        print("Audio file not found, skipping video generation.")
        return

    # Load audio
    audio_clip = AudioFileClip(audio_path)
    duration = audio_clip.duration
    
    # Images to show
    image_files = [
        "assets/images/Alfons_Mucha_-_1894_-_Gismonda.jpg",
        "assets/images/Alphonse_Mucha_-_Zodiac.jpg",
        "assets/images/Mucha_Reverie.jpg",
        "assets/images/Mucha_Dance_1898.jpg",
        "assets/images/Mucha_Kouzlo_slova_Slovanska_epopej_Praha_6265.JPG"
    ]
    
    # Filter existing images
    valid_images = [img for img in image_files if os.path.exists(img)]
    if not valid_images:
        print("No images found for video.")
        return

    # Calculate duration per image
    clip_duration = duration / len(valid_images)
    
    clips = []
    for img_path in valid_images:
        # Resize to common height to avoid issues, e.g. 720p
        clip = ImageClip(img_path).with_duration(clip_duration)
        # Simple resize if needed, but ImageClip handles it if we compose
        # Let's try to resize to a fixed height to be safe
        # clip = clip.resized(height=720) 
        # Note: .resized() method in v2 might be .with_effects([vfx.Resize(...)]) or just .resize() depending on subversion
        # In v2.x, it is often .resized() or using effects.
        # Let's stick to simple first.
        clips.append(clip)
        
    final_clip = concatenate_videoclips(clips, method="compose")
    final_clip = final_clip.with_audio(audio_clip)
    
    output_path = "assets/video/mucha_intro.mp4"
    if not os.path.exists("assets/video"):
        os.makedirs("assets/video")
        
    final_clip.write_videofile(output_path, fps=24, codec="libx264", audio_codec="aac")
    print(f"Video generated at {output_path}")

if __name__ == "__main__":
    download_audio()
    generate_video()
