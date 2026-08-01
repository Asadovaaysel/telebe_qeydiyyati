import json

# Tələbə məlumatlarını yadda saxlayacağımız faylın adı
DATA_FAYLI = "kurs_telebeleri.json"


def data_oxu():
    # Bu funksiya fayldakı köhnə tələbələri oxuyur
    try:
        with open(DATA_FAYLI, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        # Fayl yoxdursa, deməli sistem təzədir, boş lüğət qaytarırıq
        return {}


def data_yaz(data):
    # Yeni tələbə əlavə olunanda faylı yeniləyən funksiya
    with open(DATA_FAYLI, "w", encoding="utf-8") as f:
        # indent=4 yazırıq ki, faylın içi səliqəli, alt-alta düşsün
        json.dump(data, f, indent=4, ensure_ascii=False)


def telebe_qeydiyyati():
    baza = data_oxu()

    print("\n>>> YENİ TƏLƏBƏ DAXİL ET <<<")
    t_id = input("Tələbə ID nömrəsi: ")

    # Eyni ID ilə iki tələbə qeydiyyatı olmasın deyə yoxlayırıq
    if t_id in baza:
        print("⚠ Bu ID ilə tələbə artıq qeydiyyatdan keçib!")
        return

    ad_soyad = input("Ad və Soyad: ")
    kurs_adi = input("Daxil olduğu kurs (Məs: Python): ")
    odenis = float(input("Aylıq ödəniş məbləği (AZN): "))

    # Məlumatları lüğət (dict) daxilində qruplaşdırırıq
    baza[t_id] = {
        "ad_soyad": ad_soyad,
        "kurs": kurs_adi,
        "odenis": odenis,
        "status": "Aktiv",
    }

    data_yaz(baza)
    print(f"✅ {ad_soyad} sistemə uğurla əlavə edildi.")


def telebe_siyahisi():
    baza = data_oxu()

    if not baza:
        print("\n⚠ Sistemdə qeydiyyatda olan tələbə yoxdur.")
        return

    print("\n" + "*" * 20 + " AKTİV TƏLƏBƏLƏR " + "*" * 20)
    # Lüğətin içini dövrə salıb ekrana çıxarırıq
    for k, v in baza.items():
        print(
            f"ID: {k} | Tələbə: {v['ad_soyad']} | Kurs: {v['kurs']} | Ödəniş: {v['odenis']} AZN"
        )
    print("*" * 57)


def əsas_menyu():
    # İstifadəçi çıxış edənə qədər fırlanan əsas menyu
    while True:
        print("\n--- TƏDRİS MƏRKƏZİ İDARƏETMƏ SİSTEMİ ---")
        print("1. Mövcud Tələbələrin Siyahısı")
        print("2. Yeni Tələbə Qeydiyyatı")
        print("3. Sistemdən Çıxış")

        secim = input("Əməliyyat nömrəsini daxil edin: ")

        if secim == "1":
            telebe_siyahisi()
        elif secim == "2":
            telebe_qeydiyyati()
        elif secim == "3":
            print("Sistem bağlandı. Uğurlar!")
            break
        else:
            print("⚠ Yanlış seçim etdiniz, yenidən yoxlayın.")


if __name__ == "__main__":
    # Proqramı burasından başladırıq
    əsas_menyu()
