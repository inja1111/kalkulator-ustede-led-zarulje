# -*- coding: utf-8 -*-
print("Dobrodošli u kalkulator uštede energije korištenjem LED rasvjete! 💡\n")


def jednostavni_izracun():
    print("\n-- BRZI IZRAČUN ZA CIJELO KUĆANSTVO --")
    broj_zarulja = int(input("Koliko ukupno imate žarulja u prostoru? "))
    sati_dnevno = float(
        input("Koliko prosječno sati dnevno koristite sve žarulje zajedno? ").replace(
            ",", "."
        )
    )

    klasicna_watt = float(
        input("Snaga Vaših klasičnih žarulja (u W): ")
        .lower()
        .replace("w", "")
        .strip()
        .replace(",", ".")
    )
    led_watt = float(
        input("Snaga LED žarulja (u W): ")
        .lower()
        .replace("w", "")
        .strip()
        .replace(",", ".")
    )

    ukupno_sati = sati_dnevno * broj_zarulja
    cijena_po_kwh = 0.14

    klasicna_kwh = (klasicna_watt * ukupno_sati * 30) / 1000
    led_kwh = (led_watt * ukupno_sati * 30) / 1000

    klasicna_cijena = round(klasicna_kwh * cijena_po_kwh, 2)
    led_cijena = round(led_kwh * cijena_po_kwh, 2)
    usteda = round(klasicna_cijena - led_cijena, 2)

    print("\n--- MJESEČNA POTROŠNJA ---")
    print(
        f"Klasične žarulje ({klasicna_watt}W): {klasicna_kwh:.2f} kWh / {klasicna_cijena} €"
    )
    print(f"LED žarulje ({led_watt}W):      {led_kwh:.2f} kWh / {led_cijena} €")
    print(f"Ušteda: {usteda} € mjesečno / {usteda * 12} € godišnje")


def detaljni_izracun():
    print("\n-- DETALJNI IZRAČUN PO ŽARULJAMA --")
    broj_zarulja = int(input("Koliko imate žarulja u prostoru? "))
    klasicna_watt = float(
        input("Snaga Vaših klasičnih žarulja (u W): ")
        .lower()
        .replace("w", "")
        .strip()
        .replace(",", ".")
    )
    led_watt = float(
        input("Snaga LED žarulja (u W): ")
        .lower()
        .replace("w", "")
        .strip()
        .replace(",", ".")
    )

    cijena_po_kwh = 0.14

    sati_koristenja = []
    for i in range(broj_zarulja):
        sati = float(
            input(f"Koliko sati dnevno koristite žarulju {i+1}? ").replace(",", ".")
        )
        sati_koristenja.append(sati)

    ukupno_sati = sum(sati_koristenja)

    klasicna_kwh = (klasicna_watt * ukupno_sati * 30) / 1000
    led_kwh = (led_watt * ukupno_sati * 30) / 1000

    klasicna_cijena = round(klasicna_kwh * cijena_po_kwh, 2)
    led_cijena = round(led_kwh * cijena_po_kwh, 2)
    usteda = round(klasicna_cijena - led_cijena, 2)

    print("\n--- MJESEČNA POTROŠNJA ---")
    print(
        f"Klasične žarulje ({klasicna_watt}W): {klasicna_kwh:.2f} kWh / {klasicna_cijena} €"
    )
    print(f"LED žarulje ({led_watt}W):      {led_kwh:.2f} kWh / {led_cijena} €")
    print(f"Ušteda: {usteda} € mjesečno / {usteda * 12} € godišnje")


# === Pitanje korisniku na početku ===
print("Odaberite način izračuna:")
print("1. Brzi izračun za cijelo kućanstvo (jednostavan)")
print("2. Detaljni izračun po žarulji (točniji)")
izbor = input("Unesite broj opcije (1 ili 2): ")

if izbor == "1":
    jednostavni_izracun()
elif izbor == "2":
    detaljni_izracun()
else:
    print("Nevažeći unos. Pokrenite ponovno.")
