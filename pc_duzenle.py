import os
import shutil
import subprocess
import winreg
import ctypes
from pathlib import Path

HEDEF_KLASOR_ADI = "PC"

def masaustu_klasorlerini_bul():
    klasorler = []

    kisisel = Path(os.path.join(os.path.expanduser("~"), "Desktop"))
    if not kisisel.exists():
        kisisel = Path(os.path.join(os.path.expanduser("~"), "OneDrive", "Masaüstü"))
    if not kisisel.exists():
        kisisel = Path(os.path.join(os.path.expanduser("~"), "Masaüstü"))
    if kisisel.exists():
        klasorler.append(kisisel)

    public_yollar = [
        Path("C:/Users/Public/Desktop"),
        Path(os.environ.get("PUBLIC", "C:/Users/Public")) / "Desktop",
    ]
    for p in public_yollar:
        if p.exists() and p not in klasorler:
            klasorler.append(p)

    return klasorler

def masaustunu_duzenle():
    print("=== MASAÜSTÜ DÜZENLENİYOR ===")
    masaustu_klasorleri = masaustu_klasorlerini_bul()

    if not masaustu_klasorleri:
        print("Hiçbir masaüstü klasörü bulunamadı.")
        return

    ana_masaustu = masaustu_klasorleri[0]
    hedef_klasor = ana_masaustu / HEDEF_KLASOR_ADI
    hedef_klasor.mkdir(exist_ok=True)

    tasinan = 0
    for masaustu in masaustu_klasorleri:
        print(f"\nTaranıyor: {masaustu}")
        for dosya in masaustu.iterdir():
            if dosya.name == HEDEF_KLASOR_ADI:
                continue
            if dosya.name.lower() in ("pc_duzenle.py", "pc_duzenle.bat"):
                continue

            hedef_dosya = hedef_klasor / dosya.name
            sayac = 1
            while hedef_dosya.exists():
                if dosya.is_dir():
                    hedef_dosya = hedef_klasor / f"{dosya.name}_{sayac}"
                else:
                    hedef_dosya = hedef_klasor / f"{dosya.stem}_{sayac}{dosya.suffix}"
                sayac += 1

            try:
                shutil.move(str(dosya), str(hedef_dosya))
                tasinan += 1
                print(f"Taşındı: {dosya.name} -> {HEDEF_KLASOR_ADI}/")
            except PermissionError:
                print(f"İZİN YOK (yönetici olarak çalıştırman gerekebilir): {dosya.name}")
            except Exception as e:
                print(f"Hata ({dosya.name}): {e}")

    print(f"\nToplam {tasinan} öğe '{HEDEF_KLASOR_ADI}' klasörüne taşındı.")

def taskbari_sola_al():
    print("\n=== TASKBAR SOLA ALINIYOR ===")
    try:
        anahtar = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced",
            0, winreg.KEY_SET_VALUE
        )
        winreg.SetValueEx(anahtar, "TaskbarAl", 0, winreg.REG_DWORD, 0)
        winreg.CloseKey(anahtar)
        print("Registry ayarlandı. Explorer yeniden başlatılıyor...")
        subprocess.run(["taskkill", "/f", "/im", "explorer.exe"], shell=True)
        subprocess.Popen("explorer.exe")
        print("Taskbar artık solda.")
    except Exception as e:
        print(f"Taskbar ayarlanırken hata: {e}")

def duvar_kagidini_degistir():
    print("\n=== DUVAR KAĞIDI DEĞİŞTİRİLİYOR ===")
    # Scriptin bulunduğu klasörde 1.jpg veya 1.png ara
    script_klasoru = Path(__file__).parent
    aday_dosyalar = ["1.jpg", "1.jpeg", "1.png"]

    bulunan = None
    for ad in aday_dosyalar:
        aday = script_klasoru / ad
        if aday.exists():
            bulunan = aday
            break

    if not bulunan:
        print(f"'{script_klasoru}' içinde 1.jpg / 1.jpeg / 1.png bulunamadı.")
        print("Resmi script ile AYNI klasöre koyup tekrar dene.")
        return

    try:
        tam_yol = str(bulunan.resolve())
        SPI_SETDESKWALLPAPER = 20
        SPIF_UPDATEINIFILE = 0x01
        SPIF_SENDCHANGE = 0x02
        ctypes.windll.user32.SystemParametersInfoW(
            SPI_SETDESKWALLPAPER, 0, tam_yol, SPIF_UPDATEINIFILE | SPIF_SENDCHANGE
        )
        print(f"Duvar kağıdı değiştirildi: {bulunan.name}")
    except Exception as e:
        print(f"Duvar kağıdı değiştirilirken hata: {e}")

if __name__ == "__main__":
    masaustunu_duzenle()
    taskbari_sola_al()
    duvar_kagidini_degistir()
    print("\nTüm işlemler tamamlandı.")
    input("Kapatmak için Enter'a bas...")
