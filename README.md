# 🎙️ Ses & Yazı Asistanı

Modern arayüze sahip bu proje; mikrofon üzerinden yapılan konuşmaları anlık olarak yazıya dökebilen ve aynı zamanda Türkçe ↔ İngilizce sesli çeviri yapabilen gelişmiş bir masaüstü uygulamasıdır.

Uygulama, çoklu iş parçacığı (multi-threading) desteği sayesinde arka planda ses işleme yaparken arayüzün akıcı kalmasını sağlar. Böylece donma veya gecikme olmadan gerçek zamanlı kullanım sunar.

---

# ✨ Özellikler

## 🗣️ Canlı Sesten Yazıya
- Mikrofon üzerinden alınan sesi gerçek zamanlı olarak algılar.
- Türkçe konuşmaları otomatik olarak metne dönüştürür.
- Google Speech Recognition altyapısını kullanır.

## 🌍 Çift Yönlü Sesli Çeviri
### 🇹🇷 ➜ 🇺🇸 Türkçe → İngilizce
Türkçe konuşmaları anlık olarak İngilizceye çevirir.

### 🇺🇸 ➜ 🇹🇷 İngilizce → Türkçe
İngilizce konuşmaları anlık olarak Türkçeye çevirir.

- Çevrilen metin ekranda gösterilir.
- Orijinal konuşma parantez içinde korunur.

## 🎨 Modern Arayüz
- `CustomTkinter` ile geliştirilmiş şık ve modern tasarım
- Dark Mode desteği
- Kullanıcı profil paneli
- Akıcı ve kullanıcı dostu kullanım deneyimi

## 🔇 Akıllı Gürültü Engelleme
- Dinleme başlamadan önce ortam sesini analiz eder.
- Gürültüyü filtreleyerek daha doğru sonuçlar üretir.

## ⏱️ Otomatik Zaman Aşımı
- 20 saniye boyunca ses algılanmazsa dinleme otomatik durur.
- Gereksiz kaynak kullanımını önler.

## 📜 Gerçek Zamanlı Log Sistemi
- Konsol çıktıları uygulama arayüzüne aktarılır.
- Thread-safe yapı sayesinde arayüz donmaz.

---

# 🛠️ Kullanılan Teknolojiler

| Teknoloji | Açıklama |
|---|---|
| Python 3 | Ana programlama dili |
| CustomTkinter | Modern GUI tasarımı |
| SpeechRecognition | Ses tanıma işlemleri |
| deep-translator | Dil çeviri sistemi |
| Pillow (PIL) | Görsel işlemleri |
| PyAudio | Mikrofon erişimi |
| Threading | Çoklu iş parçacığı yönetimi |

---

# 📦 Kurulum

## 1️⃣ Depoyu Klonlayın

```bash
git clone https://github.com/MustafaBite/Ses_yazi.git
cd Ses_yazi
```

---

## 2️⃣ Gerekli Kütüphaneleri Kurun

```bash
pip install customtkinter speechrecognition deep-translator Pillow PyAudio
```

---

## ⚠️ PyAudio Kurulum Notu

Bazı işletim sistemlerinde `PyAudio` kurulumu sırasında hata alınabilir.

### Windows
```bash
pip install pyaudio
```

### macOS
```bash
brew install portaudio
pip install pyaudio
```

### Linux (Ubuntu/Debian)
```bash
sudo apt install portaudio19-dev
pip install pyaudio
```

---

# ▶️ Uygulamayı Çalıştırma

Ana arayüzü başlatmak için:

```bash
python main_app.py
```

Alternatif olarak aşağıdaki dosyalar doğrudan çalıştırılabilir:

```bash
python ses_yazi.py
```

```bash
python cevirmen.py
```

---

# 📂 Proje Yapısı

```text
Ses_yazi/
│
├── main_app.py      # Ana GUI uygulaması
├── ses_yazi.py      # Türkçe ses → yazı modülü
├── cevirmen.py      # Sesli çeviri sistemi
├── profile.png      # Kullanıcı profil görseli
└── README.md
```

---

# 📖 Kullanım

1. Uygulamayı başlatın.
2. Kullanmak istediğiniz modu seçin:
   - Ses → Yazı
   - TR → EN
   - EN → TR
3. ▶ Başlat butonuna basın.
4. Ortam gürültüsü analizi için birkaç saniye sessiz kalın.
5. "Konuşun..." mesajından sonra konuşmaya başlayın.
6. İşlemi bitirmek için ⏹ Durdur butonuna basın.

---

# 🧠 Teknik Detaylar

- Asenkron çalışan thread yapısı kullanılmıştır.
- GUI bloklanmadan arka planda ses işleme yapılır.
- Google Speech Recognition API kullanılır.
- Çeviri işlemleri `deep-translator` ile gerçekleştirilir.
- Thread-safe log sistemi mevcuttur.

---

# 🚀 Gelecekte Eklenebilecek Özellikler

- Daha fazla dil desteği
- Ses kaydı alma
- Yapay zekâ destekli konuşma analizi
- Offline çalışma modu
- Tema özelleştirmeleri
- Sesli geri bildirim sistemi

---

# 👨‍💻 Geliştirici

GitHub: [MustafaBite](https://github.com/MustafaBite)

---

# ⭐ Destek

Projeyi faydalı bulduysan:
- ⭐ Repo'ya yıldız bırakmayı unutma
- 🍴 Forklayarak geliştirebilirsin
- 🛠️ Katkı sağlayabilirsin

---
