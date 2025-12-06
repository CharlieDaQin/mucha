import os
import requests
import urllib.parse

ASSETS_DIR = "assets/images"
AUDIO_DIR = "assets/audio"

# 穆夏代表作系列：花卉 (1898) 与 星辰 (1902)
FILES = [
    "https://commons.wikimedia.org/wiki/Special:FilePath/Alfons_Mucha_-_1898_-_The_Flowers_Lily.jpg",
    "https://commons.wikimedia.org/wiki/Special:FilePath/Alfons_Mucha_-_1898_-_The_Flowers_Carnation.jpg",
    "https://commons.wikimedia.org/wiki/Special:FilePath/Alfons_Mucha_-_Die_Rose_-_1898.jpeg",
    "https://commons.wikimedia.org/wiki/Special:FilePath/Alfons_Mucha_-_1898_-_The_Flowers_Iris.jpg",
    "https://commons.wikimedia.org/wiki/Special:FilePath/Alfons_Mucha_-_The_Moon,_1902.jpg",
    "https://commons.wikimedia.org/wiki/Special:FilePath/Alfons_Mucha_-_Stars-Etoile_du_Matin_(Morning_star),_1902.jpg",
    "https://commons.wikimedia.org/wiki/Special:FilePath/Alfons_Mucha_-_Stars-Etoile_Du_Soir_(evening_star),_1902.jpg",
    "https://commons.wikimedia.org/wiki/Special:FilePath/Alfons_Mucha_-_The_Pole_Star,_1902.jpg"
]

# 背景音乐：萨蒂 - 裸体歌舞 No.1 (公有领域)
AUDIO_URL = "https://upload.wikimedia.org/wikipedia/commons/3/35/Gymnopedie_No_1.ogg"

def download_file(url, folder):
    if not os.path.exists(folder):
        os.makedirs(folder)
    
    # 从URL解析文件名
    parsed = urllib.parse.urlparse(url)
    filename = os.path.basename(parsed.path)
    if "Special:FilePath" in url:
        filename = url.split('/')[-1]
    
    # 解码并清理文件名
    filename = urllib.parse.unquote(filename).replace(" ", "_")
    local_path = os.path.join(folder, filename)
    
    if os.path.exists(local_path):
        print(f"文件已存在: {local_path}")
        return local_path

    print(f"正在下载 {url} 到 {local_path}...")
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36'
        }
        r = requests.get(url, headers=headers, allow_redirects=True)
        if r.status_code == 200:
            with open(local_path, 'wb') as f:
                f.write(r.content)
            print("完成。")
            return local_path
        else:
            print(f"下载失败: {r.status_code}")
    except Exception as e:
        print(f"下载错误: {e}")
    return None

if __name__ == "__main__":
    print("开始下载额外素材...")
    for url in FILES:
        download_file(url, ASSETS_DIR)
    
    download_file(AUDIO_URL, AUDIO_DIR)
    print("所有下载任务完成。")