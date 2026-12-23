# Canonnect – Inteligentna platforma za Canon PowerShot G7 X

## O projektu

Canonnect je digitalna platforma namijenjena korisnicima i vlasnicima Canon PowerShot G7 X fotoaparata. Cilj projekta je da olakša iznajmljivanje fotoaparata, upravljanje rezervacijama i edukaciju korisnika.

## Članovi tima

- Ivona Dabović 
- Irena Selčanin

## Trenutne funkcionalnosti

- Obračun cijene iznajmljivanja, dostave i depozita
- Rezervacije i provjera dostupnosti fotoaparata
- Registracija korisnika
- Standardno i premium članstvo
- Canonnect Academy
- Preporuke za podešavanje fotoaparata

## Arhitektura aplikacije

```mermaid
flowchart TD
    A[Korisnik] --> B[Canonnect aplikacija]
    B --> C[Rezervacije]
    B --> D[Upravljanje korisnicima]
    B --> E[Canonnect Academy]
    B --> F[Smart Camera Assistant]
    C --> G[Obračun cijene]
    E --> D
    C --> H[Podaci o rezervacijama]
    D --> I[Podaci o korisnicima]
```

U trenutnoj fazi projekta podaci se čuvaju u Python listama i rječnicima. U narednim fazama planirano je povezivanje sa bazom podataka i razvoj korisničkog interfejsa.

## Tehnologije

- Python
- Google Colab
- Pytest
- GitHub
- GitHub Actions

## Testiranje

Za provjeru funkcionalnosti napravljeno je 12 automatskih testova pomoću pytest biblioteke.

Pokretanje testova:

```bash
pip install -r requirements.txt
python -m pytest test_main.py -q
```

Svih 12 testova uspješno je prošlo u Google Colabu.

## Plan daljeg razvoja

- Canonnect Print Studio
- Sistem bodova lojalnosti i popusta
- Simulacija plaćanja
- Baza podataka
- Poslovna analitika i predviđanje potražnje
- Korisnički interfejs
