import customtkinter as ctk
from PIL import Image
import threading
import sys
import os

# İlgili scriptleri içe aktarıyoruz
import ses_yazi
import cevirmen

class StdoutRedirector:
    def __init__(self, text_widget, app):
        self.text_widget = text_widget
        self.app = app

    def write(self, string):
        # Tkinter thread-safe olmadığı için UI güncellemelerini after ile yapıyoruz
        self.app.after(0, self.text_widget.insert, "end", string)
        self.app.after(0, self.text_widget.see, "end")

    def flush(self):
        pass

class SesYaziApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Ses & Yazı Asistanı")
        self.geometry("450x650")
        self.resizable(False, False)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.worker_thread = None

        # --- Üst Çubuk (Profil ve Ayarlar) ---
        self.top_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.top_frame.pack(fill="x", padx=20, pady=20)

        # Profil Resmi (Varsa yükle, yoksa placeholder)
        self.profile_image = None
        if os.path.exists("profile.png"):
            try:
                # CustomTkinter'da Image.open(path) kullanılıyor
                self.profile_image = ctk.CTkImage(light_image=Image.open("profile.png"), 
                                                  dark_image=Image.open("profile.png"), 
                                                  size=(50, 50))
            except Exception as e:
                print(e)
                pass
        
        # Resim varsa image parametresi ekle, yoksa sadece boşluk
        if self.profile_image:
            self.profile_label = ctk.CTkLabel(self.top_frame, text="", image=self.profile_image, width=50, height=50)
        else:
            self.profile_label = ctk.CTkLabel(self.top_frame, text="👤", width=50, height=50, font=ctk.CTkFont(size=30))
        self.profile_label.pack(side="left", padx=(0, 10))

        # Kullanıcı Bilgisi
        self.user_info_frame = ctk.CTkFrame(self.top_frame, fg_color="transparent")
        self.user_info_frame.pack(side="left")
        
        self.name_label = ctk.CTkLabel(self.user_info_frame, text="Kullanıcı", font=ctk.CTkFont(size=16, weight="bold"))
        self.name_label.pack(anchor="w")
        
        self.role_label = ctk.CTkLabel(self.user_info_frame, text="Hoş Geldiniz", font=ctk.CTkFont(size=12), text_color="gray")
        self.role_label.pack(anchor="w")

        # Ayarlar Butonu
        self.settings_btn = ctk.CTkButton(self.top_frame, text="⚙", width=40, height=40, font=ctk.CTkFont(size=20), fg_color="transparent", border_width=1, hover_color="#2b2b2b")
        self.settings_btn.pack(side="right")

        # --- Ana İçerik ---
        self.content_frame = ctk.CTkFrame(self)
        self.content_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        self.title_label = ctk.CTkLabel(self.content_frame, text="Mod Seçimi", font=ctk.CTkFont(size=18, weight="bold"))
        self.title_label.pack(pady=(15, 5))

        # Mod Seçimi
        self.radio_var = ctk.StringVar(value="ses_yazi")
        
        self.rb1 = ctk.CTkRadioButton(self.content_frame, text="Canlı Sesten Yazıya (Türkçe)", variable=self.radio_var, value="ses_yazi")
        self.rb1.pack(pady=10, padx=20, anchor="w")

        self.rb2 = ctk.CTkRadioButton(self.content_frame, text="Çevirmen (TR -> EN)", variable=self.radio_var, value="cevirmen_1")
        self.rb2.pack(pady=10, padx=20, anchor="w")

        self.rb3 = ctk.CTkRadioButton(self.content_frame, text="Çevirmen (EN -> TR)", variable=self.radio_var, value="cevirmen_2")
        self.rb3.pack(pady=10, padx=20, anchor="w")

        # Butonlar
        self.btn_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        self.btn_frame.pack(pady=20)

        self.start_btn = ctk.CTkButton(self.btn_frame, text="▶ Başlat", fg_color="#3b82f6", hover_color="#2563eb", command=self.start_process)
        self.start_btn.pack(side="left", padx=10)

        self.stop_btn = ctk.CTkButton(self.btn_frame, text="⏹ Durdur", fg_color="#ef4444", hover_color="#dc2626", command=self.stop_process, state="disabled")
        self.stop_btn.pack(side="left", padx=10)

        # Log/Çıktı Ekranı
        self.log_textbox = ctk.CTkTextbox(self.content_frame, height=200, wrap="word", font=ctk.CTkFont(family="Consolas", size=12))
        self.log_textbox.pack(fill="both", expand=True, padx=15, pady=(0, 15))
        
        # Yönlendirme (Print çıktılarını textbox'a aktarır)
        sys.stdout = StdoutRedirector(self.log_textbox, self)

    def start_process(self):
        secim = self.radio_var.get()
        
        self.start_btn.configure(state="disabled")
        self.stop_btn.configure(state="normal")
        self.rb1.configure(state="disabled")
        self.rb2.configure(state="disabled")
        self.rb3.configure(state="disabled")
        
        self.log_textbox.delete("0.0", "end")
        print("İşlem başlatılıyor...")

        # Thread içinde çalıştır ki arayüz donmasın
        if secim == "ses_yazi":
            self.worker_thread = threading.Thread(target=ses_yazi.canli_sesten_yaziya, daemon=True)
        elif secim == "cevirmen_1":
            self.worker_thread = threading.Thread(target=cevirmen.cevirmen_uygulamasi, args=("1",), daemon=True)
        elif secim == "cevirmen_2":
            self.worker_thread = threading.Thread(target=cevirmen.cevirmen_uygulamasi, args=("2",), daemon=True)
            
        self.worker_thread.start()
        
        # Thread durumunu izlemek için
        self.check_thread()

    def check_thread(self):
        # Thread canlı ise devam et, değilse arayüzü sıfırla
        if self.worker_thread and self.worker_thread.is_alive():
            self.after(500, self.check_thread)
        else:
            self.reset_ui()

    def stop_process(self):
        # Bayrakları false yap, mevcut işlemler bitsin
        ses_yazi.is_running = False
        cevirmen.is_running = False
        
        print("\nDurduruluyor... (Mevcut dinleme tamamlanana kadar bekleyiniz)")
        self.stop_btn.configure(state="disabled")

    def reset_ui(self):
        self.start_btn.configure(state="normal")
        self.stop_btn.configure(state="disabled")
        self.rb1.configure(state="normal")
        self.rb2.configure(state="normal")
        self.rb3.configure(state="normal")
        print("\n[Program sonlandı veya durduruldu]")

if __name__ == "__main__":
    app = SesYaziApp()
    app.mainloop()
