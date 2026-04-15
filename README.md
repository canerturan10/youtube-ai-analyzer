# 🎬 YouTube AI Comment Analyzer

A smart Python tool that extracts comments from any YouTube video and generates a comprehensive sentiment and insight analysis using AI (via OpenRouter).

Bu proje, YouTube Data API v3 kullanarak belirtilen bir videonun en popüler yorumlarını çeker ve bu yorumları yapay zeka yardımıyla analiz ederek izleyici tepkisini, övgü/şikayetleri ve sıkça sorulan soruları raporlar.

## ✨ Özellikler

* **Otomatik Veri Çekme:** YouTube API'si ile manuel uğraşa gerek kalmadan yorumları otomatik olarak toplar.
* **Yapay Zeka Destekli Analiz:** OpenRouter altyapısındaki ücretsiz ve akıllı dil modellerini (LLM) kullanarak yorumları okur ve derinlemesine bir özet çıkarır.
* **Kapsamlı Raporlama:** Olumlu/olumsuz duygu durum analizi, en çok konuşulan konular ve kitle sorularını Markdown formatında profesyonelce sunar.
* **Esnek Model Yapısı:** Sadece bir satır kod değiştirerek farklı AI modelleri (Llama, Gemini, Claude vb.) ile çalıştırılabilir.

## 🛠️ Kullanılan Teknolojiler

* **Dil:** Python 3.x
* **API Bağlantıları:** `google-api-python-client` (YouTube Data API v3)
* **LLM İstemcisi:** `openai` (OpenRouter entegrasyonu için)
* **Çevre Değişkenleri:** `python-dotenv`

## 🚀 Kurulum

Projeyi kendi bilgisayarınızda çalıştırmak için aşağıdaki adımları izleyin.

### 1. Projeyi Klonlayın
```bash
git clone [https://github.com/KULLANICI_ADIN/youtube-ai-analyzer.git](https://github.com/KULLANICI_ADIN/youtube-ai-analyzer.git)
cd youtube-ai-analyzer

2. Gerekli Kütüphaneleri Kurun
pip install google-api-python-client openai python-dotenv

3. API Şifrelerini Ayarlayın
YOUTUBE_API_KEY=sizin_youtube_api_anahtariniz
OPENROUTER_API_KEY=sizin_openrouter_api_anahtariniz

python youtube_analiz.py

Örnek Rapor Çıktısı:
📊 YOUTUBE YORUM ANALİZ RAPORU 📊
==================================================
1. İzleyici Tepkisi: %60 Olumlu, %30 Nötr, %10 Olumsuz.
2. En Çok Övülenler: İçerik kalitesi ve sunucunun enerjisi.
3. Sık Sorulan Sorular: "İkinci bölüm ne zaman gelecek?" ve "Kullanılan kameranın markası nedir?"