import os
from dotenv import load_dotenv
from googleapiclient.discovery import build
from openai import OpenAI

# --- 1. AYARLAR VE ŞİFRELER ---
load_dotenv(override=True)
youtube_api_key = os.getenv("YOUTUBE_API_KEY")
openrouter_api_key = os.getenv("OPENROUTER_API_KEY")

if not youtube_api_key or not openrouter_api_key:
    print("Hata: .env dosyasında API anahtarları eksik!")
    exit()

# OpenRouter İstemcisini Hazırla
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
openai = OpenAI(base_url=OPENROUTER_BASE_URL, api_key=openrouter_api_key)

# --- 2. YOUTUBE YORUM ÇEKME FONKSİYONU ---
def videodan_yorum_cek(video_id, maksimum_yorum=30):
    youtube = build('youtube', 'v3', developerKey=youtube_api_key)
    request = youtube.commentThreads().list(
        part="snippet",
        videoId=video_id,
        maxResults=maksimum_yorum,
        textFormat="plainText"
    )
    
    try:
        response = request.execute()
        yorumlar = []
        for item in response.get('items', []):
            yorum = item['snippet']['topLevelComment']['snippet']['textDisplay']
            yorumlar.append(yorum)
        return yorumlar
    except Exception as e:
        print(f"YouTube'a bağlanırken hata oluştu: {e}")
        return []

# --- 3. YAPAY ZEKA İSTEMLERİ (PROMPTS) ---
system_prompt = """Sen uzman bir YouTube veri analistisin.
Sana bir videoya ait kullanıcı yorumlarının bir listesi verilecek.
Görevin şu 3 şeyi yapmaktır:
1. İzleyicilerin genel tepkisini (Olumlu/Olumsuz/Nötr oranını tahmin ederek) özetlemek.
2. Yorumlarda en çok övülen veya en çok şikayet edilen şeyleri bulmak.
3. İnsanların en çok sorduğu veya merak ettiği 2 soruyu (varsa) çıkarmak.

Yanıtını profesyonel, net ve okunması kolay bir Markdown formatında ver."""

user_prompt_prefix = """Aşağıda bir YouTube videosundan çekilen en popüler yorumlar bulunmaktadır. 
Lütfen yukarıdaki talimatlara göre bu yorumları analiz et:

YORUMLAR:
"""

# --- 4. YAPAY ZEKA ANALİZ FONKSİYONU ---
def yorumlari_analiz_et(yorumlar_listesi):
    yorumlar_metni = "\n- ".join(yorumlar_listesi)
    
    analiz_mesajlari = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt_prefix + "\n- " + yorumlar_metni}
    ]
    
    # Asla hata vermeyen sihirli OpenRouter ID'mizi kullanıyoruz
    response = openai.chat.completions.create(
        model="openrouter/free", 
        messages=analiz_mesajlari
    )
    
    return response.choices[0].message.content

# --- FİNAL: SİSTEMİ ÇALIŞTIRMA ---

# DİKKAT: Dizi fragmanının YouTube linkindeki 'v=' kısmından sonraki kodu buraya yaz!
test_video_id = "BURAYA_FRAGMAN_IDSINI_YAZ" # Örnek: dQw4w9WgXcQ

print(f"Adım 1: {test_video_id} ID'li videonun yorumları YouTube'dan çekiliyor...")

cekilen_yorumlar = videodan_yorum_cek(test_video_id, maksimum_yorum=30) 

if cekilen_yorumlar:
    print(f"Adım 2: Başarıyla {len(cekilen_yorumlar)} adet yorum çekildi. Yapay zeka analizi başlıyor...\n")
    
    analiz_raporu = yorumlari_analiz_et(cekilen_yorumlar)
    
    print("📊 YOUTUBE YORUM ANALİZ RAPORU 📊")
    print("=" * 50)
    print(analiz_raporu)
else:
    print("Yorum çekilemedi. Lütfen Video ID'sini doğru girdiğinden emin ol.")