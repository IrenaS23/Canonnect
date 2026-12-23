
def obracun_cijene(broj_dana, lokacija):

    if broj_dana <= 0:
        raise ValueError("Broj dana mora biti veći od 0.")

    if broj_dana < 3:
        cijena = broj_dana * 25
    else:
        cijena = broj_dana * 20

    standardne_lokacije = [
        "Voli Ulcinj",
        "Ada Bojana",
        "BIG Fashion Podgorica",
        "Technomax Zabjelo"
    ]

    dostava = 0 if lokacija in standardne_lokacije else 2

    ukupno = cijena + dostava
    depozit = ukupno * 0.5 if broj_dana > 5 else 0

    return {
        "broj_dana": broj_dana,
        "lokacija": lokacija,
        "cijena_iznajmljivanja": cijena,
        "dostava": dostava,
        "ukupno": ukupno,
        "depozit": depozit
    }

from datetime import date

fotoaparati = ["Canon 1", "Canon 2"]
rezervacije = []

def provjeri_dostupnost(fotoaparat, pocetak, kraj):

    for rezervacija in rezervacije:
        if rezervacija["fotoaparat"] == fotoaparat:
            if pocetak <= rezervacija["kraj"] and kraj >= rezervacija["pocetak"]:
                return False

    return True


def kreiraj_rezervaciju(ime, fotoaparat, pocetak, kraj, lokacija):

    pocetak = date.fromisoformat(pocetak)
    kraj = date.fromisoformat(kraj)

    if fotoaparat not in fotoaparati:
        return "Fotoaparat ne postoji."

    if kraj < pocetak:
        return "Datumi nijesu ispravni."

    if not provjeri_dostupnost(fotoaparat, pocetak, kraj):
        return "Fotoaparat nije dostupan u izabranom terminu."

    broj_dana = (kraj - pocetak).days + 1

    rezervacija = {
        "korisnik": ime,
        "fotoaparat": fotoaparat,
        "pocetak": pocetak,
        "kraj": kraj,
        "lokacija": lokacija,
        "obracun": obracun_cijene(broj_dana, lokacija)
    }

    rezervacije.append(rezervacija)

    return rezervacija

class Korisnik:

    def __init__(self, ime, prezime, email):
        self.ime = ime
        self.prezime = prezime
        self.email = email
        self.clanstvo = "Standardno"
        self.bodovi = 0

    def aktiviraj_premium(self):
        self.clanstvo = "Premium"

    def prikazi_podatke(self):
        return {
            "ime": self.ime,
            "prezime": self.prezime,
            "email": self.email,
            "clanstvo": self.clanstvo,
            "bodovi": self.bodovi
        }


korisnici = {}

def registruj_korisnika(ime, prezime, email):

    if email in korisnici:
        return "Korisnik sa ovom email adresom već postoji."

    korisnik = Korisnik(ime, prezime, email)
    korisnici[email] = korisnik

    return korisnik.prikazi_podatke()


tutorijali = [
    {"naziv": "Osnove korišćenja fotoaparata", "premium": False},
    {"naziv": "Kako prebaciti fotografije na telefon", "premium": False},
    {"naziv": "Osnovna podešavanja blica", "premium": False},
    {"naziv": "Podešavanja za noćno fotografisanje", "premium": True},
    {"naziv": "Profesionalni portreti", "premium": True},
    {"naziv": "Podešavanja za fotografije na plaži", "premium": True}
]

def dostupni_tutorijali(email):

    if email not in korisnici:
        return "Korisnik nije registrovan."

    korisnik = korisnici[email]

    return [
        tutorijal["naziv"]
        for tutorijal in tutorijali
        if not tutorijal["premium"] or korisnik.clanstvo == "Premium"
    ]

def preporuci_podesavanja(vrsta_fotografije, osvjetljenje):

    podesavanja = {
        "portret": {"rezim": "Av", "blenda": "f/2.8"},
        "priroda": {"rezim": "Av", "blenda": "f/5.6"},
        "pokret": {"rezim": "Tv", "brzina_zatvaraca": "1/500"},
        "nocna": {"rezim": "Av", "blenda": "f/2.8"}
    }

    iso_vrijednosti = {
        "jako": 125,
        "srednje": 400,
        "slabo": 1600
    }

    if vrsta_fotografije not in podesavanja:
        return "Nepoznata vrsta fotografije."

    if osvjetljenje not in iso_vrijednosti:
        return "Nepoznati uslovi osvjetljenja."

    preporuka = podesavanja[vrsta_fotografije].copy()
    preporuka["ISO"] = iso_vrijednosti[osvjetljenje]

    return preporuka
