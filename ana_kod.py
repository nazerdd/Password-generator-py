import secrets
import string

def sifre_uret(uzunluk):
    karakterler = string.ascii_letters + string.digits + string.punctuation
    yeni_sifre = ''.join(secrets.choice(karakterler) for i in range(uzunluk))
    return yeni_sifre

def sifre_kontrol(sifre):
    puan = 0
    has_upper = any(c.isupper() for c in sifre)
    has_lower = any(c.islower() for c in sifre)
    has_digit = any(c.isdigit() for c in sifre)
    has_special = any(c in string.punctuation for c in sifre)

    if len(sifre) >= 8: puan += 1
    if has_upper and has_lower: puan += 1
    if has_digit: puan += 1
    if has_special: puan += 1

    return puan

def dosyaya_kaydet(sifre):
    # 'a' (append) modu: Dosya varsa sonuna ekler, yoksa oluşturur.
    with open("kayitli_sifreler.txt", "a", encoding="utf-8") as dosya:
        dosya.write(f"Sifre: {sifre}\n")
    print("--> Şifre 'kayitli_sifreler.txt' dosyasına başarıyla kaydedildi!")


print("\n--- ŞİFRE ANALİZ VE ÜRETİM ARACINA HOŞ GELDİN ---")

while True:
    secim = input("\n1- Şifre Üret\n2- Şifre Analiz Et\n3- Çıkış\nSeçimin: ")
    
    if secim == "1":
        u = int(input("Kaç karakter olsun? "))
        yeni_sifre = sifre_uret(u) # Şifreyi ürettik ve bir değişkene atadık
        print("Üretilen Şifre:", yeni_sifre)
        
        # Kullanıcıya kaydetmek isteyip istemediğini soralım
        cevap = input("Bu şifre dosyaya kaydedilsin mi? (e/h): ")
        if cevap.lower() == "e":
            dosyaya_kaydet(yeni_sifre)
        
    elif secim == "2":
        s = input("Analiz edilecek şifreyi gir: ")
        puan = sifre_kontrol(s)
        print(f"Puan: {puan}/4")
        if puan < 3:
            print("Uyarı: Şifreniz zayıf!")
        else:
            print("Tebrikler: Güçlü bir şifre.")
            
    elif secim == "3":
        print("Görüşmek üzere!")
        break