import json
import os
import requests

def download_images():
    with open('data/mucha.json', 'r') as f:
        data = json.load(f)
    
    if not os.path.exists('assets/images'):
        os.makedirs('assets/images')
    
    mapping = {}
    
    # Download gallery images
    for item in data['gallery']:
        url = item['image_url']
        filename = os.path.basename(url)
        # Fix for wikimedia filenames that might have URL encoding or extra params
        if 'Special:FilePath' in url:
            filename = url.split('/')[-1]
        
        local_path = f"assets/images/{filename}"
        
        # Handle the case where filename might be just 'Mucha_Medea.jpg' without path
        if not filename.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
             filename += ".jpg"
             local_path = f"assets/images/{filename}"

        print(f"Downloading {url} to {local_path}...")
        try:
            # For Wikimedia Special:FilePath, we need to follow redirects
            headers = {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36'
            }
            r = requests.get(url, headers=headers, allow_redirects=True)
            if r.status_code == 200:
                with open(local_path, 'wb') as f:
                    f.write(r.content)
                item['image_url'] = local_path
                mapping[url] = local_path
            else:
                print(f"Failed to download {url}: Status {r.status_code}")
        except Exception as e:
            print(f"Error downloading {url}: {e}")

    # Save updated JSON
    with open('data/mucha.json', 'w') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print("Download complete and JSON updated.")

if __name__ == "__main__":
    download_images()
