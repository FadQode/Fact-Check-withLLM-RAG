import json
import pandas as pd

# Path ke file JSON TikTok
json_path = "tiktokdata.json"

# Buka file dan load JSON
with open(json_path, "r", encoding="utf-8") as file:
    data = json.load(file)

# Ekstrak data penting saja
simplified_data = []

for item in data:
    if "authorMeta" in item:
        simplified_data.append({
            "Akun": item["authorMeta"].get("nickName"),
            "Profil TikTok": item["authorMeta"].get("profileUrl"),
            "Deskripsi Video": item.get("text", "").strip(),
            "Tautan Putar": item.get("playUrl"),
            "Thumbnail": item.get("coverMediumUrl"),
            "Lagu": item.get("musicName"),
            "Unduh Video": item.get("mediaUrls")[0] if item.get("mediaUrls") else None
        })

# Konversi ke DataFrame
df = pd.DataFrame(simplified_data)

# Simpan ke CSV
output_path = "tiktok_rapi.csv"
df.to_csv(output_path, index=False, encoding="utf-8")

print(f"✅ Berhasil disimpan ke: {output_path}")
