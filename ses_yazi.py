import speech_recognition as sr
import sys

# Genel kontrol bayrağı (GUI'den durdurabilmek için)
is_running = True

def canli_sesten_yaziya():
    global is_running
    is_running = True
    r = sr.Recognizer()
    
    try:
        # Mikrofonu kaynak olarak alıyoruz
        with sr.Microphone() as source:
            print("Ortam gürültüsü analiz ediliyor... Lütfen 2 saniye sessiz kalın.")
            r.adjust_for_ambient_noise(source, duration=2)
            
            print("\n" + "="*40)
            print("Mikrofon aktif! Canlı olarak dinleniyor...")
            print("Çıkmak için 'Durdur' butonuna basabilirsiniz.")
            print("Not: 20 saniye boyunca sessizlik olursa program otomatik kapanır.")
            print("="*40 + "\n")
            
            # Sürekli dinleme döngüsü
            while is_running:
                try:
                    print("Konuşun...")
                    # Sesi dinler. 20 saniye konuşulmazsa WaitTimeoutError fırlatır.
                    audio_data = r.listen(source, timeout=20, phrase_time_limit=15)
                    
                    if not is_running:
                        break
                        
                    print("Yazıya dökülüyor...")
                    # Türkçe olarak metne çevirir
                    metin = r.recognize_google(audio_data, language="tr-TR")
                    
                    print(f"-> {metin}\n")
                    
                except sr.WaitTimeoutError:
                    print("-> [20 saniye boyunca ses algılanmadı. Dinleme durduruluyor...]")
                    break  # Döngüyü kırar ve programı sonlandırır
                except sr.UnknownValueError:
                    print("-> [Söylediğiniz anlaşılamadı, lütfen tekrar edin]\n")
                except sr.RequestError as e:
                    print(f"-> [İnternet bağlantısı veya Google API hatası: {e}]\n")
                    
    except OSError:
        print("Hata: Bilgisayarınızda aktif bir mikrofon bulunamadı!")
    except KeyboardInterrupt:
        print("\nProgram sonlandırıldı.")
    except Exception as e:
        print(f"\nBeklenmeyen bir hata oluştu: {e}")

if __name__ == "__main__":
    try:
        canli_sesten_yaziya()
    except KeyboardInterrupt:
        print("\nProgram kapatılıyor.")
        sys.exit(0)
