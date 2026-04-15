import os
import re
import streamlit as st
from dotenv import load_dotenv
from googleapiclient.discovery import build
from openai import OpenAI

# --- 1. AYARLAR VE ŞİFRELER ---
load_dotenv(override=True)
youtube_api_key = os.getenv("YOUTUBE_API_KEY")
openrouter_api_key = os.getenv("OPENROUTER_API_KEY")

OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
openai = OpenAI(base_url=OPENROUTER_BASE_URL, api_key=openrouter_api_key)

# --- 2. FONKSİYONLAR ---
def video_id_ayikla(url):
    """Kullanıcı tam link girerse içinden 11 haneli ID'yi bulup çıkarır"""
    match = re.search(r"(?:v=|\/)([0-9A-Za-z_-]{11}).*", url)
    return match.group(1) if match else url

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
        return []

def yorumlari_analiz_et(yorumlar_listesi):
    yorumlar_metni = "\n- ".join(yorumlar_listesi)
    
    system_prompt = """Sen uzman bir YouTube veri analistisin. Sana verilen yorumları analiz et:
1. Genel tepki oranını (Olumlu/Olumsuz/Nötr) belirt.
2. En çok övülen ve şikayet edilen şeyleri bul.
3. Varsa izleyicilerin en çok sorduğu 2 soruyu çıkar.
Yanıtını Markdown formatında ver."""

    user_prompt_prefix = "YORUMLAR:\n"
    
    analiz_mesajlari = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt_prefix + yorumlar_metni}
    ]
    
    response = openai.chat.completions.create(
        model="openrouter/free", 
        messages=analiz_mesajlari
    )
    return response.choices[0].message.content

# --- 3. STREAMLIT WEB ARAYÜZÜ ---

# Sayfa sekmesi ayarları
st.set_page_config(page_title="YouTube Analizcisi", page_icon="🎬", layout="centered")

# Başlık ve Açıklama
st.title("🎬 YouTube Yapay Zeka Yorum Analizcisi")
st.markdown("Bir YouTube videosunun linkini girin, yapay zeka sizin için yüzlerce yorumu okuyup saniyeler içinde özetlesin!")

# Kullanıcıdan link alma kutusu
video_url = st.text_input("YouTube Video Linki veya ID'si:")

# Analiz Butonu
if st.button("🚀 Analiz Et"):
    if not youtube_api_key or not openrouter_api_key:
        st.error("Lütfen .env dosyasındaki API şifrelerinizin doğru olduğundan emin olun.")
    elif video_url:
        # Yükleme animasyonu (Spinner) başlat
        with st.spinner("Yorumlar YouTube'dan çekiliyor ve yapay zeka tarafından analiz ediliyor. Bu birkaç saniye sürebilir..."):
            
            # Arka plan işlemleri
            gercek_id = video_id_ayikla(video_url)
            cekilen_yorumlar = videodan_yorum_cek(gercek_id)
            
            if cekilen_yorumlar:
                rapor = yorumlari_analiz_et(cekilen_yorumlar)
                
                # Başarı mesajı ve raporu ekrana basma
                st.success(f"Başarıyla {len(cekilen_yorumlar)} adet yorum analiz edildi!")
                st.markdown("---")
                st.markdown(rapor)
            else:
                st.error("Yorumlar çekilemedi. Linkin doğru olduğundan emin olun (Video gizli veya yorumlara kapalı olabilir).")
    else:
        st.warning("Lütfen analize başlamadan önce bir YouTube linki girin.")