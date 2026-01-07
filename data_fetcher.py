import os
import time
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

MAPBOX_TOKEN = os.getenv("MAPBOX_TOKEN")

if MAPBOX_TOKEN is None:
    raise ValueError("Mapbox token not found. Please set MAPBOX_TOKEN in .env file.")

IMAGE_SIZE = "256x256"
ZOOM_LEVEL = 16
RAW_DATA_PATHS = [
    "data/raw/train(1).xlsx",
    "data/raw/test2.xlsx"
]

IMAGE_DIR = "images/zoom_16"
SLEEP_TIME = 0.15       
REQUEST_TIMEOUT = 10

def ensure_dir():
    os.makedirs(IMAGE_DIR, exist_ok=True)

def load_all_data():
    dfs = []
    for path in RAW_DATA_PATHS:
        if os.path.exists(path):
            print(f"[INFO] Loading {path}")
            dfs.append(pd.read_excel(path))
        else:
            raise FileNotFoundError(f"Missing file: {path}")
    df = pd.concat(dfs, ignore_index=True)
    return df

def normalize_id(pid):
    """Convert id to clean string (no .0)"""
    return str(pid).split(".")[0]

def build_mapbox_url(lat, lon):
    return (
        f"https://api.mapbox.com/styles/v1/mapbox/satellite-streets-v12/static/"
        f"{lon},{lat},{ZOOM_LEVEL}/"
        f"{IMAGE_SIZE}"
        f"?access_token={MAPBOX_TOKEN}"
    )

def download_image(url, save_path):
    if os.path.exists(save_path):
        return False  # already downloaded
    try:
        r = requests.get(url, timeout=REQUEST_TIMEOUT)
        if r.status_code == 200:
            with open(save_path, "wb") as f:
                f.write(r.content)
            return True
        else:
            print(f"[WARN] {r.status_code} → {save_path}")
            return False
    except Exception as e:
        print(f"[ERROR] {save_path}: {e}")
        return False

def main():
    ensure_dir()
    df = load_all_data()
    df["id_str"] = df["id"].apply(normalize_id)
    existing_ids = set(
        fname.replace(".png", "")
        for fname in os.listdir(IMAGE_DIR)
        if fname.endswith(".png")
    )
    print(f"[INFO] Found {len(existing_ids)} existing zoom-16 images")
    total = len(df)
    downloaded = 0
    skipped = 0
    for idx, row in df.iterrows():
        pid = row["id_str"]
        lat = row["lat"]
        lon = row["long"]
        img_path = os.path.join(IMAGE_DIR, f"{pid}.png")
        if pid in existing_ids:
            skipped += 1
            continue
        url = build_mapbox_url(lat, lon)
        success = download_image(url, img_path)
        if success:
            downloaded += 1
            print(f"[OK] {img_path}")
        time.sleep(SLEEP_TIME)
        if (idx + 1) % 200 == 0:
            print(
                f"[PROGRESS] {idx+1}/{total} "
                f"(downloaded={downloaded}, skipped={skipped})"
            )
    print("[DONE]")
    print(f"Downloaded new images: {downloaded}")
    print(f"Skipped existing images: {skipped}")

if __name__ == "__main__":
    main()
