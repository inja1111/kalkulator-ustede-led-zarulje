# Kalkulator uštede s LED žaruljama

Ova aplikacija omogućuje korisnicima izračun mjesečne i godišnje uštede korištenjem LED rasvjete u odnosu na klasične žarulje.

## Funkcionalnosti

- Dva načina izračuna:
  1. **Jednostavni izračun** – za cijelo kućanstvo (s prosječnim korištenjem)
  2. **Detaljni izračun** – za svaku žarulju posebno
- Podržava unos vrijednosti sa zarezom i jedinicama (`w`, `W`, `60w`,itd.)
- Računa kWh i trošak po zadanoj cijeni struje (0.14 €/kWh)
- Ispisuje mjesečnu i godišnju potrošnju i uštedu

## Kako pokrenuti

1. Otvori terminal
2. Pokreni program:
3. Slijedi upute u terminalu

```bash
python main.py

# Primjer korištenja
Odaberite način izračuna:
1. Brzi izračun za cijelo kućanstvo (jednostavan)
2. Detaljni izračun po žarulji (točniji)
Unesite broj opcije (1 ili 2): 1

Koliko ukupno imate žarulja? 4
Koliko sati dnevno ih koristite sve zajedno? 5
Snaga klasičnih žarulja? 60w
Snaga LED žarulja? 9w

# Buduće nadogradnje (planirane, ali trenutno nisu implementirane):

Dodavanje grafičkog sučelja 

Spremanje rezultata u CSV i PDF formate

Uvoz korisničkih podataka iz datoteka

Podrška za više tarifa (dnevna/noćna)

Višejezična verzija (HR/EN)

Dodavanje procjene emisije CO₂ i ekološke uštede

Cilj: napraviti jednostavnu, intuitivnu aplikaciju koju bi mogao koristiti bilo tko – neovisno o dobi ili tehničkom znanju.

Inja Grgac