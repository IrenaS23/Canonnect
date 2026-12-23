
import pytest

from main import (
    obracun_cijene,
    kreiraj_rezervaciju,
    rezervacije,
    registruj_korisnika,
    korisnici,
    dostupni_tutorijali,
    preporuci_podesavanja
)


@pytest.fixture(autouse=True)
def priprema_testova():
    rezervacije.clear()
    korisnici.clear()


def test_cijena_jedan_dan():
    rezultat = obracun_cijene(1, "Voli Ulcinj")
    assert rezultat["ukupno"] == 25


def test_cijena_dva_dana():
    rezultat = obracun_cijene(2, "Ada Bojana")
    assert rezultat["ukupno"] == 50


def test_cijena_tri_dana():
    rezultat = obracun_cijene(3, "BIG Fashion Podgorica")
    assert rezultat["ukupno"] == 60


def test_dostava():
    rezultat = obracun_cijene(1, "Centar Podgorice")
    assert rezultat["dostava"] == 2
    assert rezultat["ukupno"] == 27


def test_depozit():
    rezultat = obracun_cijene(6, "Technomax Zabjelo")
    assert rezultat["depozit"] == 60


def test_neispravan_broj_dana():
    with pytest.raises(ValueError):
        obracun_cijene(0, "Voli Ulcinj")


def test_uspjesna_rezervacija():
    rezultat = kreiraj_rezervaciju(
        "Ana", "Canon 1", "2027-01-05",
        "2027-01-07", "Voli Ulcinj"
    )
    assert rezultat["obracun"]["ukupno"] == 60


def test_zauzet_fotoaparat():
    kreiraj_rezervaciju(
        "Ana", "Canon 1", "2027-01-05",
        "2027-01-07", "Voli Ulcinj"
    )

    rezultat = kreiraj_rezervaciju(
        "Milica", "Canon 1", "2027-01-06",
        "2027-01-08", "Ada Bojana"
    )

    assert rezultat == "Fotoaparat nije dostupan u izabranom terminu."


def test_registracija():
    rezultat = registruj_korisnika(
        "Ana", "Marković", "ana@gmail.com"
    )
    assert rezultat["clanstvo"] == "Standardno"


def test_standardni_tutorijali():
    registruj_korisnika(
        "Milica", "Jovanović", "milica@hotmail.com"
    )
    assert len(dostupni_tutorijali("milica@hotmail.com")) == 3


def test_premium_tutorijali():
    registruj_korisnika(
        "Ana", "Marković", "ana@gmail.com"
    )
    korisnici["ana@gmail.com"].aktiviraj_premium()
    assert len(dostupni_tutorijali("ana@gmail.com")) == 6


def test_preporuka_podesavanja():
    rezultat = preporuci_podesavanja("portret", "jako")
    assert rezultat["ISO"] == 125
    assert rezultat["rezim"] == "Av"
