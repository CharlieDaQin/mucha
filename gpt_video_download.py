import os
from moviepy import *
import moviepy.audio.fx as afx

ASSETS_DIR = "assets/images"
AUDIO_PATH = "assets/audio/Gymnopedie_No_1.ogg"
OUTPUT_PATH = "assets/video/mucha_detailed_biography.mp4"

IMAGES = {
    "Birth": "Alfons_Mucha_-_1894_-_Gismonda.jpg",
    "Study": "Mucha_Reverie.jpg",
    "Paris": "Alphonse_Mucha_-_Zodiac.jpg",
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
    "Gismonda": "Alfons_Mucha_-_1894_-_Gismonda.jpg",
    "Zodiac": "Alphonse_Mucha_-_Zodiac.jpg"
}

def get_path(key):
    f = IMAGES.get(key)
    if not f: return None
    p = os.path.join(ASSETS_DIR, f)
    if os.path.exists(p): return p
    for name in os.listdir(ASSETS_DIR):
        if key.split("_")[-1].lower() in name.lower():
            return os.path.join(ASSETS_DIR, name)
    return None

def make_slide(key, duration, title=None, subtitle=None):
    p = get_path(key)
    w, h = 3840, 2160
    if not p:
        img = ColorClip(size=(w, h), color=(0,0,0), duration=duration)
        clips = [img]
    else:
        img = ImageClip(p).with_duration(duration)
        iw, ih = img.size
        ratio = max(w/iw, h/ih)
        new_w = int(iw * ratio * 1.08)
        img = img.resized(width=new_w)
        cw, ch = img.size
        x0 = -(cw - w) / 2
        y0 = -(ch - h) / 2
        img = img.with_position(lambda t: (x0 + (t/duration)*60, y0))
        clips = [img]

    if title or subtitle:
        bar = ColorClip(size=(w, int(h*0.18)), color=(0,0,0), duration=duration).with_opacity(0.55).with_position(('center','bottom'))
        clips.append(bar)
    if title:
        t1 = TextClip(text=title, font="Arial", font_size=96, color="white", stroke_color="black", stroke_width=2, method="caption", size=(int(w*0.9), None)).with_position((w//2, int(h*0.83)), relative=True).with_duration(duration)
        clips.append(t1)
    if subtitle:
        t2 = TextClip(text=subtitle, font="Arial", font_size=54, color="#FFD700", stroke_color="black", stroke_width=1, method="caption", size=(int(w*0.9), None)).with_position((w//2, int(h*0.91)), relative=True).with_duration(duration)
        clips.append(t2)
    return CompositeVideoClip(clips, size=(w, h)).with_duration(duration)

def main():
    scenes = [
        ("Birth", 45, "阿尔丰斯·穆夏 (1860–1939)", "摩拉维亚的宗教与民俗美学启蒙 · Moravian origins"),
        ("Study", 45, "维也纳与慕尼黑的系统训练", "写实与版画技法 · Academic foundations"),
        ("Paris", 45, "巴黎时期与剧场海报突破", "莎拉·伯恩哈特合作 · Bernhardt posters"),
        ("Season_Spring", 20, "《四季》：春", "纯真与苏醒 · Innocence & Awakening"),
        ("Season_Summer", 20, "《四季》：夏", "温暖与丰饶 · Warmth & Abundance"),
        ("Season_Autumn", 20, "《四季》：秋", "收获与果实 · Harvest & Fruits"),
        ("Season_Winter", 20, "《四季》：冬", "霜冻与内省 · Frost & Introspection"),
        ("Flower_Lily", 20, "《花卉》：百合", "纯洁与优雅 · Purity & Elegance"),
        ("Flower_Carnation", 20, "《花卉》：康乃馨", "激情与活力 · Passion & Vitality"),
        ("Flower_Rose", 20, "《花卉》：玫瑰", "美丽与荆棘 · Beauty & Thorn"),
        ("Flower_Iris", 20, "《花卉》：鸢尾", "神秘与深度 · Mystery & Depth"),
        ("Star_Moon", 25, "《星辰》：月亮", "夜之守护 · Guardian of Night"),
        ("Star_Morning", 25, "《星辰》：晨星", "黎明信使 · Herald of Dawn"),
        ("Star_Evening", 25, "《星辰》：昏星", "休憩之约 · Promise of Rest"),
        ("Star_Pole", 25, "《星辰》：北极星", "指引之光 · Guiding Light"),
        ("Gismonda", 30, "《吉斯蒙达》：分层动画与石版质感", "历史背景标签 · Lithography & context"),
        ("Zodiac", 30, "《黄道十二宫》与大众传播", "新艺术的公共性 · Legacy & reach"),
    ]
    clips = [make_slide(k, d, t, s) for (k,d,t,s) in scenes]
    final = concatenate_videoclips(clips, method="compose")
    if os.path.exists(AUDIO_PATH):
        a = AudioFileClip(AUDIO_PATH)
        if a.duration < final.duration:
            times = int(final.duration / a.duration) + 1
            a = concatenate_audioclips([a]*times)
        a = a.subclipped(0, final.duration)
        a = a.with_effects([afx.AudioFadeIn(2), afx.AudioFadeOut(5)])
        final = final.with_audio(a)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    final.write_videofile(OUTPUT_PATH, fps=24, codec="libx264", audio_codec="aac", bitrate="20000k")
    print("OK:", OUTPUT_PATH)

if __name__ == "__main__":
    main()