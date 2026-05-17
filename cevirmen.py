import speech_recognition as sr
from deep_translator import GoogleTranslator
import sys

# Genel kontrol bayrağı (GUI'den durdurabilmek için)
is_running = True

def cevirmen_uygulamasi(secim="1"):
    global is_running
    is_running = True
    r = sr.Recognizer()
    
    if secim == "1":
        kaynak_dil_kodu = "tr-TR"
        kaynak_dil = "tr"
        hedef_dil = "en"
        print("\n[Mod: Türkçe dinlenip İngilizce'ye çevrilecek]")
    elif secim == "2":
        kaynak_dil_kodu = "en-US"
        kaynak_dil = "en"
        hedef_dil = "tr"
        print("\n[Mod: İngilizce dinlenip Türkçe'ye çevrilecek]")
    else:
        print("\nGeçersiz seçim yaptınız. İşlem iptal ediliyor.")
        return

    # Çeviri aracını başlatıyoruz
    ceviri_araci = GoogleTranslator(source=kaynak_dil, target=hedef_dil)

    try:
        with sr.Microphone() as source:
            print("Ortam gürültüsü analiz ediliyor... Lütfen 2 saniye sessiz kalın.")
            r.adjust_for_ambient_noise(source, duration=2)
            
            print("\n" + "="*60)
            print("Dinleniyor... Konuşmaya başlayabilirsiniz.")
            print(">>> ÇIKMAK İÇİN: Arayüzden 'Durdur' butonuna basın <<<")
            print("Not: 20 saniye sessizlik olursa otomatik durdurulur.")
            print("="*60 + "\n")
            
            # Dinleme döngüsü
            while is_running:
                try:
                    print("Konuşun...")
                    # Sesi dinle (20 sn zaman aşımı)
                    audio_data = r.listen(source, timeout=20, phrase_time_limit=15)
                    
                    if not is_running:
                        break
                        
                    # Sesi, seçilen dilde yazıya dök
                    orijinal_metin = r.recognize_google(audio_data, language=kaynak_dil_kodu)
                    
                    # Metni hedef dile çevir
                    cevrilmis_metin = ceviri_araci.translate(orijinal_metin)
                    
                    # İstenen formatta ekrana yazdır: Çevrilmiş Metin (Orijinal Metin)
                    print(f"-> {cevrilmis_metin} ({orijinal_metin})\n")
                    
                except sr.WaitTimeoutError:
                    print("-> [20 saniye boyunca ses algılanmadı. İşlem durduruluyor...]")
                    break # İç döngüyü kır
                except sr.UnknownValueError:
                    print("-> [Söylediğiniz anlaşılamadı, lütfen tekrar edin]\n")
                except sr.RequestError as e:
                    print(f"-> [Ses tanıma veya çeviri sırasında bağlantı hatası: {e}]\n")
                except Exception as e:
                    print(f"-> [Beklenmeyen bir hata oluştu: {e}]\n")
                    
    except OSError:
        print("Hata: Bilgisayarınızda aktif bir mikrofon bulunamadı!")
    except KeyboardInterrupt:
        print("\n\n[İşlem durduruldu.]")

if __name__ == "__main__":
    try:
        # CLI'dan çalıştırılırsa basit bir menü
        sec = input("Lütfen mod seçin (1: TR->EN, 2: EN->TR): ").strip()
        if sec in ["1", "2"]:
            cevirmen_uygulamasi(sec)
        else:
            print("Geçersiz seçim.")
    except KeyboardInterrupt:
        print("\n\nProgram kapatılıyor.")
        sys.exit(0)
