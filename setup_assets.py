import json
import os
import requests
import time
from moviepy import *
from moviepy.video.io.VideoFileClip import VideoFileClip

# Define correct remote URLs for problematic images
IMAGE_FIXES = {
    "Mucha_Medea.jpg": "https://commons.wikimedia.org/wiki/Special:FilePath/Alfons_Mucha_-_Medea.jpg",
    "Mucha_Reverie.jpg": "https://commons.wikimedia.org/wiki/Special:FilePath/Reverie_1897.jpg",
    "Mucha_Dance_1898.jpg": "https://commons.wikimedia.org/wiki/Special:FilePath/Alfons_Mucha_-_1898_-_Dance.jpg",
    "Alfons_Mucha_-_1894_-_Gismonda.jpg": "https://commons.wikimedia.org/wiki/Special:FilePath/Alfons_Mucha_-_1894_-_Gismonda.jpg",
    "Alfons_Mucha_-_Le_Pater_01.jpg": "https://commons.wikimedia.org/wiki/Special:FilePath/Alfons_Mucha_-_Le_Pater_01.jpg",
    "12_mucha_documentsdecoratifs_1901.jpg": "https://commons.wikimedia.org/wiki/Special:FilePath/12_mucha_documentsdecoratifs_1901.jpg",
    "Alphonse_Mucha_-_Zodiac.jpg": "https://commons.wikimedia.org/wiki/Special:FilePath/Alphonse_Mucha_-_Zodiac.jpg",
    "Alfons_Mucha_-_1896_-_Spring.jpg": "https://commons.wikimedia.org/wiki/Special:FilePath/Alfons_Mucha_-_1896_-_Spring.jpg",
    "Alfons_Mucha_-_1896_-_Summer.jpg": "https://commons.wikimedia.org/wiki/Special:FilePath/Alfons_Mucha_-_1896_-_Summer.jpg",
    "Alfons_Mucha_-_1896_-_Autumn.jpg": "https://commons.wikimedia.org/wiki/Special:FilePath/Alfons_Mucha_-_1896_-_Autumn.jpg",
    "Alfons_Mucha_-_1896_-_Winter.jpg": "https://commons.wikimedia.org/wiki/Special:FilePath/Alfons_Mucha_-_1896_-_Winter.jpg",
    "Mucha_Kouzlo_slova_Slovanska_epopej_Praha_6265.JPG": "https://commons.wikimedia.org/wiki/Special:FilePath/Mucha_Kouzlo_slova_Slovanska_epopej_Praha_6265.JPG",
    "Slavnost_svatovitova_na_rujane.jpg": "https://commons.wikimedia.org/wiki/Special:FilePath/Slavnost_svatovitova_na_rujane.jpg",
    "Mucha_Zruseni_nevolnictvi.jpg": "https://commons.wikimedia.org/wiki/Special:FilePath/Mucha_Zruseni_nevolnictvi.jpg"
}

def ensure_dirs():
    for d in ['assets/images', 'assets/audio', 'assets/video']:
        if not os.path.exists(d):
            os.makedirs(d)

def download_file(url, local_path):
    if os.path.exists(local_path) and os.path.getsize(local_path) > 0:
        print(f"File exists: {local_path}")
        return True
    
    print(f"Downloading {url} to {local_path}...")
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36'
        }
        r = requests.get(url, headers=headers, allow_redirects=True, timeout=30)
        if r.status_code == 200:
            with open(local_path, 'wb') as f:
                f.write(r.content)
            return True
        else:
            print(f"Failed to download {url}: Status {r.status_code}")
            return False
    except Exception as e:
        print(f"Error downloading {url}: {e}")
        return False

def setup_images(data):
    print("Setting up images...")
    for item in data['gallery']:
        # Determine correct filename and URL
        original_url = item.get('source', item['image_url'])
        
        # Extract filename
        filename = os.path.basename(item['image_url'])
        if 'assets/images/' in filename: # Already local path in JSON
            filename = filename.replace('assets/images/', '')
        
        # Check if we have a fix for this file
        remote_url = None
        
        # Try to find a fix based on filename
        if filename in IMAGE_FIXES:
            remote_url = IMAGE_FIXES[filename]
        # If not found, and current URL is local, we are in trouble unless we use source
        elif 'assets/images' in item['image_url']:
             # Try to construct from source if it is a wikimedia file page
             if 'commons.wikimedia.org/wiki/File:' in item['source']:
                 fname = item['source'].split('File:')[-1]
                 remote_url = f"https://commons.wikimedia.org/wiki/Special:FilePath/{fname}"
        else:
            remote_url = item['image_url']

        if remote_url:
            local_path = f"assets/images/{filename}"
            if download_file(remote_url, local_path):
                item['image_url'] = local_path
            else:
                print(f"WARNING: Could not download image for {item['title']}")

def setup_audio(data):
    print("Setting up audio (placeholder - will need actual generation logic separately if using API)...")
    # In this script, we just ensure paths are set. 
    # The actual audio generation requires calling the mcp tool, which I can't do from inside this python script directly 
    # unless I use a library that wraps it, but here I am running inside the environment.
    # So I will just mark where the audio SHOULD be.
    # I will generate audio using tool calls AFTER this script runs, or I can try to simulate it?
    # No, I must use the mcp tool from the agent context.
    # So here I just define the expected paths.
    
    if 'tour' in data and 'stops' in data['tour']:
        for stop in data['tour']['stops']:
            filename = f"tour_stop_{stop['id']}.mp3"
            stop['audio_url'] = f"assets/audio/{filename}"
            # I will generate these files in the next step using tool calls

def generate_video(data):
    print("Generating video...")
    # This function will be called after images and audio are ready.
    # Since I don't have audio yet, I can't generate the full video.
    # I will create a simple slideshow video WITHOUT audio for now, or with placeholder silence.
    
    images = []
    for item in data['gallery']:
        if os.path.exists(item['image_url']):
            images.append(item['image_url'])
    
    if not images:
        print("No images found for video.")
        return

    # Select a few images for the intro video
    selected_images = images[:5] # First 5 images
    clips = []
    for img_path in selected_images:
        clip = ImageClip(img_path).set_duration(3).resize(height=720)
        clips.append(clip)
    
    if clips:
        video = concatenate_videoclips(clips, method="compose")
        video_path = "assets/video/mucha_intro.mp4"
        video.write_videofile(video_path, fps=24)
        print(f"Video generated at {video_path}")

def main():
    ensure_dirs()
    
    with open('data/mucha.json', 'r') as f:
        data = json.load(f)
    
    setup_images(data)
    setup_audio(data)
    
    with open('data/mucha.json', 'w') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        
    # generate_video(data) # I'll run this separately after ensuring assets are there

if __name__ == "__main__":
    main()
