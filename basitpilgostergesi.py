from time import sleep 

def pil_gosterge(pil_yuzde):
    if pil_yuzde > 80:
        ledler = ["🟢", "🟢", "🟢"] 
    elif pil_yuzde > 40:
        ledler = ["🟢", "🟡", "⚫"]  
    elif pil_yuzde > 15:
        ledler = ["🔴", "⚫", "⚫"]  
    else:
        ledler = ["⚫", "⚫", "⚫"] 

    print(f"\n🔋 Pil Yüzdesi: %{pil_yuzde}")
    print(" ".join(ledler))
    print("--------------------")

while True:
    try:
        giris = input("\nPil yüzdesini gir (0-100) veya çıkmak için 'x'e bas: ")
        if giris.lower() == 'x':
            print("👋 Çıkış komutu alındı. Simülasyon sonlandırılıyor.")
            break
        pil = int(giris)
        if 0 <= pil <= 100:
            pil_gosterge(pil)
        else:
            print("❗ Lütfen 0 ile 100 arasında bir değer gir.")
        
        sleep(0.5)
        
    except ValueError:
        print("❗ Geçersiz giriş. Lütfen bir sayı (0-100) veya 'x' gir.")
