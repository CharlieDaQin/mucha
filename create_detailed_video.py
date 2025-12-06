import os
from moviepy import *
import moviepy.audio.fx as afx

# 配置
ASSETS_DIR = "assets/images"
AUDIO_PATH = "assets/audio/Gymnopedie_No_1.ogg"
OUTPUT_PATH = "assets/video/mucha_detailed_biography.mp4"
FONT_SIZE_TITLE = 80
FONT_SIZE_SUB = 40

# 素材映射
IMAGES = {
    "Gismonda": "Alfons_Mucha_-_1894_-_Gismonda.jpg",
    "Reverie": "Mucha_Reverie.jpg", 
    "Zodiac": "Alphonse_Mucha_-_Zodiac.jpg",
    "Season_Spring": "Alfons_Mucha_-_1896_-_Spring.jpg",
    "Season_Summer": "Alfons_Mucha_-_1896_-_Summer.jpg",
    "Season_Autumn": "Alfons_Mucha_-_1896_-_Autumn.jpg",
    "Season_Winter": "Alfons_Mucha_-_1896_-_Winter.jpg",
    "Flower_Lily": "Alfons_Mucha_-_1898_-_The_Flowers_Lily.jpg",
    "Flower_Carnation": "Alfons_Mucha_-_1898_-_The_Flowers_Carnation.jpg",
    "Flower_Rose": "Alfons_Mucha_-_Die_Rose_-_1898.jpeg",
    "Flower_Iris": "Alfons_Mucha_-_1898_-_The_Flowers_Iris.jpg",
    "Star_Moon": "Alfons_Mucha_-_The_Moon,_1902.jpg",
    "Star_Morning": "Alfons_Mucha_-_Stars-Etoile_du_Matin_(Morning_star),_1902.jpg",
    "Star_Evening": "Alfons_Mucha_-_Stars-Etoile_Du_Soir_(evening_star),_1902.jpg",
    "Star_Pole": "Alfons_Mucha_-_The_Pole_Star,_1902.jpg",
    "Slav_Epic": "Mucha_Kouzlo_slova_Slovanska_epopej_Praha_6265.JPG"
}

def get_path(key):
    filename = IMAGES.get(key)
    if not filename: return None
    path = os.path.join(ASSETS_DIR, filename)
    if os.path.exists(path):
        return path
    # 模糊匹配查找
    for f in os.listdir(ASSETS_DIR):
        if key.split("_")[-1].lower() in f.lower(): 
            return os.path.join(ASSETS_DIR, f)
    return None

def make_slide(image_key, duration, title_text=None, subtitle_text=None):
    path = get_path(image_key)
    if not path:
        print(f"警告: 缺失素材 {image_key}")
        return ColorClip(size=(1920, 1080), color=(0,0,0), duration=duration)
    
    # 创建图片片段
    img = ImageClip(path).with_duration(duration)
    
    # 调整大小以覆盖屏幕 (Zoom to fill)
    w, h = 1920, 1080
    iw, ih = img.size
    ratio = max(w/iw, h/ih)
    
    # 稍微放大一点用于推拉效果 (1.1倍)
    scale_factor = ratio * 1.1
    new_w = int(iw * scale_factor)
    
    # 修复 moviepy v2 resized 参数问题
    img = img.resized(width=new_w)
    
    # 推镜效果：从中心偏左移动到中心偏右
    cw, ch = img.size
    x_start = -(cw - w) / 2
    y_start = -(ch - h) / 2
    
    # 简单的水平移动
    img = img.with_position(lambda t: (x_start + (t/duration)*50, y_start))

    clips = [img]
    
    # 字幕背景遮罩
    if title_text or subtitle_text:
        overlay = ColorClip(size=(1920, 300), color=(0,0,0), duration=duration).with_opacity(0.6).with_position(('center', 'bottom'))
        clips.append(overlay)

    if title_text:
        try:
            txt = TextClip(
                text=title_text,
                font="Arial",
                font_size=FONT_SIZE_TITLE,
                color='white',
                stroke_color='black',
                stroke_width=2,
                method='caption',
                size=(1800, None)
            ).with_position(('center', 800)).with_duration(duration)
            clips.append(txt)
        except Exception as e:
            print(f"TextClip 标题错误: {e}")

    if subtitle_text:
        try:
            sub = TextClip(
                text=subtitle_text,
                font="Arial",
                font_size=FONT_SIZE_SUB,
                color='#FFD700', # 金色
                stroke_color='black',
                stroke_width=1,
                method='caption',
                size=(1800, None)
            ).with_position(('center', 950)).with_duration(duration)
            clips.append(sub)
        except Exception as e:
            print(f"TextClip 副标题错误: {e}")

    return CompositeVideoClip(clips, size=(1920, 1080)).with_duration(duration)

def main():
    print("正在生成详细介绍视频...")
    
    # 定义场景 (Key, Duration, Title, Subtitle)
    scenes = [
        ("Gismonda", 12, "Alphonse Mucha", "Master of Art Nouveau | 新艺术运动大师"),
        ("Reverie", 12, "The Mucha Style", "Harmony of Line and Color | 线条与色彩的和谐"),
        ("Season_Spring", 10, "The Seasons: Spring", "Innocence and Awakening | 纯真与苏醒"),
        ("Season_Summer", 10, "The Seasons: Summer", "Warmth and Abundance | 温暖与丰饶"),
        ("Season_Autumn", 10, "The Seasons: Autumn", "Harvest and Fruits | 收获与果实"),
        ("Season_Winter", 10, "The Seasons: Winter", "Frost and Introspection | 霜冻与内省"),
        ("Flower_Lily", 10, "The Flowers: Lily", "Purity and Elegance | 纯洁与优雅"),
        ("Flower_Carnation", 10, "The Flowers: Carnation", "Passion and Vitality | 激情与活力"),
        ("Flower_Rose", 10, "The Flowers: Rose", "Beauty and Thorn | 美丽与荆棘"),
        ("Flower_Iris", 10, "The Flowers: Iris", "Mystery and Depth | 神秘与深度"),
        ("Star_Moon", 12, "The Moon", "Silent Guardian of Night | 夜晚的沉默守护者"),
        ("Star_Morning", 12, "Morning Star", "Herald of the Dawn | 黎明的信使"),
        ("Star_Evening", 12, "Evening Star", "Promise of Rest | 休憩的许诺"),
        ("Star_Pole", 12, "Pole Star", "Guiding Light | 指引之光"),
        ("Slav_Epic", 15, "The Slav Epic", "A Monument to a People | 民族的丰碑"),
        ("Zodiac", 15, "Legacy", "Art for Everyone | 属于每个人的艺术")
    ]
    
    clips = []
    for key, dur, title, sub in scenes:
        clips.append(make_slide(key, dur, title, sub))
        
    final_clip = concatenate_videoclips(clips, method="compose")
    
    # 音频处理
    if os.path.exists(AUDIO_PATH):
        try:
            audio = AudioFileClip(AUDIO_PATH)
            if audio.duration < final_clip.duration:
                loop_count = int(final_clip.duration / audio.duration) + 1
                audio = concatenate_audioclips([audio] * loop_count)
            
            audio = audio.subclipped(0, final_clip.duration)
            audio = audio.with_effects([afx.AudioFadeIn(2), afx.AudioFadeOut(5)])
            final_clip = final_clip.with_audio(audio)
        except Exception as e:
            print(f"音频加载错误: {e}")
    
    if not os.path.exists(os.path.dirname(OUTPUT_PATH)):
        os.makedirs(os.path.dirname(OUTPUT_PATH))
        
    print(f"正在写入视频到 {OUTPUT_PATH}...")
    final_clip.write_videofile(OUTPUT_PATH, fps=24, codec='libx264', audio_codec='aac')
    print("完成！")

if __name__ == "__main__":
    main()