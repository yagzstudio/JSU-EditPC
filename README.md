<div align="center">

# 🖥️ JSU-EditPC

**Tek tıkla masaüstü düzenleyici: masaüstünü toparlar, görev çubuğunu sola alır, duvar kağıdını değiştirir.**

![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6?style=flat-square&logo=windows&logoColor=white)
![Python](https://img.shields.io/badge/python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![Lisans](https://img.shields.io/badge/lisans-MIT-green?style=flat-square)

</div>

---

## 📌 Nedir?

`pc_duzenle.py`, yeni kurulmuş veya dağınık bir Windows masaüstünü üç adımda düzenleyen bir betiktir:

1. **Masaüstünü toplar** — kullanıcı, OneDrive ve Public masaüstündeki her şeyi (klasörler ve dosyalar) `Masaüstü\PC` klasörüne taşır. Ad çakışmalarında `isim_1`, `isim_2`… şeklinde yeniden adlandırır. Betiğin kendisi (`pc_duzenle.py` / `pc_duzenle.bat`) taşınmaz.
2. **Görev çubuğunu sola alır** — `TaskbarAl = 0` kayıt defteri ayarını yazar ve `explorer.exe`'yi yeniden başlatır.
3. **Duvar kağıdını değiştirir** — betiğin yanındaki `1.jpg` / `1.jpeg` / `1.png` dosyasını (`1.jpg` öncelikli) duvar kağıdı yapar.

## 🚀 Kullanım

```bat
:: Çift tıklayarak
pc_duzenle.bat

:: veya doğrudan
python pc_duzenle.py
```

`pc_duzenle.bat` yalnızca konsol kod sayfasını UTF-8 yapıp betiği çalıştırır.

## ⚠️ Uyarılar

- Taşıma işlemi **geri alınmaz** — çalıştırmadan önce masaüstünüzün yedeğini alın.
- `explorer.exe` yeniden başlatılır; açık pencereler kısa süreliğine kapanabilir.
- Bazı sistem dosyaları için **yönetici olarak** çalıştırmak gerekebilir.

## 📁 Dosyalar

| Dosya | Açıklama |
|---|---|
| `pc_duzenle.py` | Betiğin kendisi |
| `pc_duzenle.bat` | Betiği çalıştıran kısayol |
| `1.jpg`, `3.jpg` | Duvar kağıdı adayı görseller (`1.jpg` kullanılır) |

## 📄 Lisans

[MIT](LICENSE) — © 2026 yagzstudio
