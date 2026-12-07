# -*- coding: utf-8 -*-
"""
Lucrarea de laborator nr. 3 - Cifruri polialfabetice
Sarcina 3.2 - cifrul Vigenere pentru limba romana (31 de litere)

Student: Ostrovetchii Denis

Alfabetul romanesc (31 de litere), codificat cu numerele 0..30:
    A  Ă  Â  B  C  D  E  F  G  H  I  Î  J  K  L  M  N  O  P  Q  R  S  Ș  T  Ț  U  V  W  X  Y  Z
    0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30

Model matematic:
    c_i = (m_i + k_i) mod 31
    m_i = (c_i - k_i) mod 31
Cheia se repeta ciclic pe toata lungimea mesajului.
"""

import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stdin.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ALFABET = "AĂÂBCDEFGHIÎJKLMNOPQRSȘTȚUVWXYZ"
LITERE_MICI = "aăâbcdefghiîjklmnopqrsștțuvwxyz"
N = len(ALFABET)                                   # 31


# ---------------------------------------------------------------------------
#  Utilitare
# ---------------------------------------------------------------------------
def codifica_litera(ch):
    """Returneaza codul 0..30 al literei (sau None daca nu e litera romaneasca)."""
    if ch in ALFABET:
        return ALFABET.index(ch)
    if ch in LITERE_MICI:
        return LITERE_MICI.index(ch)
    if ch == "Ş":
        return ALFABET.index("Ș")
    if ch == "ş":
        return ALFABET.index("Ș")
    if ch == "Ţ":
        return ALFABET.index("Ț")
    if ch == "ţ":
        return ALFABET.index("Ț")
    return None


def decodifica_litera(cod):
    """Inversa functiei de mai sus."""
    return ALFABET[cod % N]


def normalizare(text):
    """Elimina spatiile si trece toate literele in majuscule."""
    rezultat = []
    for ch in text:
        if ch in (" ", "\t", "\n"):
            continue
        cod = codifica_litera(ch)
        if cod is not None:
            rezultat.append(ALFABET[cod])
    return "".join(rezultat)


def valideaza_text(text):
    for ch in text:
        if ch in (" ", "\t", "\n"):
            continue
        if codifica_litera(ch) is None:
            return (False,
                    "Eroare: caracterul %r nu este permis.\n"
                    "Sunt admise doar literele alfabetului romanesc:\n"
                    "  %s" % (ch, ALFABET))
    return True, ""


def valideaza_cheie(cheie):
    """Cheia: doar litere ale alfabetului, lungime >= 7."""
    if cheie == "":
        return None, "Eroare: cheia nu poate fi vida."
    for ch in cheie:
        if codifica_litera(ch) is None:
            return None, ("Eroare: cheia trebuie sa contina doar litere ale "
                          "alfabetului romanesc (ati introdus %r)." % ch)
    if len(cheie) < 7:
        return None, ("Eroare: lungimea cheii trebuie sa fie de minimum 7 "
                      "litere (ati introdus %d)." % len(cheie))
    return normalizare(cheie), ""


def coduri_cheie(cheie, lungime):
    """Extinde cheia ciclic si returneaza lista codurilor k_i."""
    coduri = [codifica_litera(ch) for ch in cheie]
    return [coduri[i % len(coduri)] for i in range(lungime)]


# ---------------------------------------------------------------------------
#  Criptare / decriptare
# ---------------------------------------------------------------------------
def criptare_vigenere(text, cheie):
    text = normalizare(text)
    cheie = normalizare(cheie)
    ks = coduri_cheie(cheie, len(text))
    rezultat = []
    for i, ch in enumerate(text):
        m = codifica_litera(ch)
        c = (m + ks[i]) % N
        rezultat.append(decodifica_litera(c))
    return "".join(rezultat)


def decriptare_vigenere(criptograma, cheie):
    text = normalizare(criptograma)
    cheie = normalizare(cheie)
    ks = coduri_cheie(cheie, len(text))
    rezultat = []
    for i, ch in enumerate(text):
        c = codifica_litera(ch)
        m = (c - ks[i]) % N
        rezultat.append(decodifica_litera(m))
    return "".join(rezultat)


def tabel_didactic(text, cheie, mod="criptare"):
    """Tabelul cu m_i, k_i si rezultatul, ca in exemplul din enunt."""
    text = normalizare(text)
    cheie = normalizare(cheie)
    ks = coduri_cheie(cheie, len(text))
    linii = []
    for i, ch in enumerate(text):
        cod_text = codifica_litera(ch)
        if mod == "criptare":
            rez = (cod_text + ks[i]) % N
        else:
            rez = (cod_text - ks[i]) % N
        linii.append((ch, cod_text, ALFABET[ks[i]], ks[i], rez, decodifica_litera(rez)))
    return linii


def afiseaza_tabel(linii, titlu="Tabel"):
    print("\n%s:" % titlu)
    print("%-4s" % "" + "".join("%5s" % x[0] for x in linii))
    print("%-4s" % "cod" + "".join("%5d" % x[1] for x in linii))
    print("%-4s" % "k" + "".join("%5s" % x[2] for x in linii))
    print("%-4s" % "codk" + "".join("%5d" % x[3] for x in linii))
    print("%-4s" % "rez" + "".join("%5d" % x[4] for x in linii))
    print("%-4s" % "lit" + "".join("%5s" % x[5] for x in linii))


def grupeaza(text, marime=5):
    return " ".join(text[i:i + marime] for i in range(0, len(text), marime))


# ---------------------------------------------------------------------------
#  Interfata
# ---------------------------------------------------------------------------
def citeste_text(mesaj):
    while True:
        text = input(mesaj)
        ok, err = valideaza_text(text)
        if ok:
            return text
        print(err)


def citeste_cheie(mesaj):
    while True:
        k, err = valideaza_cheie(input(mesaj))
        if k is not None:
            return k
        print(err)


def meniu():
    while True:
        print("\n" + "=" * 64)
        print(" CIFRUL VIGENERE - alfabetul romanesc (31 de litere)")
        print("=" * 64)
        print("1. Criptare")
        print("2. Decriptare")
        print("3. Demo cu exemple")
        print("0. Iesire")
        opt = input("Optiune: ").strip()
        if opt == "1":
            text = citeste_text("Introduceti mesajul: ")
            cheie = citeste_cheie("Introduceti cheia (>=7 litere): ")
            print("\nText normalizat:", normalizare(text))
            print("Cheia extinsa :", "".join(ALFABET[c] for c in coduri_cheie(cheie, len(normalizare(text)))))
            afiseaza_tabel(tabel_didactic(text, cheie, "criptare"), "Pasii criptarii")
            print("\nCriptograma:", criptare_vigenere(text, cheie))
        elif opt == "2":
            text = citeste_text("Introduceti criptograma: ")
            cheie = citeste_cheie("Introduceti cheia (>=7 litere): ")
            afiseaza_tabel(tabel_didactic(text, cheie, "decriptare"), "Pasii decriptarii")
            print("\nMesajul decriptat:", decriptare_vigenere(text, cheie))
        elif opt == "3":
            demo()
        elif opt == "0":
            return
        else:
            print("Optiune invalida.")


def demo():
    print("=" * 64)
    print(" DEMO - cifrul Vigenere, alfabetul romanesc")
    print("=" * 64)

    print("\n--- Exemplul 1 (din enunt, adaptat la alfabetul de 31 de litere) ---")
    mesaj = "PER ASPERA AD ASTRA"
    cheie = "SUPER"
    print("m =", mesaj, " k =", cheie)
    print("text normalizat:", normalizare(mesaj))
    afiseaza_tabel(tabel_didactic(mesaj, cheie, "criptare"), "Criptare")
    c = criptare_vigenere(mesaj, cheie)
    print("\nCriptograma:", c)
    d = decriptare_vigenere(c, cheie)
    print("Decriptare :", d)
    print("Verificare :", "OK" if d == normalizare(mesaj) else "ESEC")

    print("\n--- Exemplul 2 (mesaj propriu) ---")
    mesaj2 = "CRIPTOGRAFIA ESTE STIINTA SECRETEI"
    cheie2 = "OSTROVETCHII"
    print("m =", mesaj2, " k =", cheie2)
    c2 = criptare_vigenere(mesaj2, cheie2)
    print("Criptograma:", grupeaza(c2))
    d2 = decriptare_vigenere(c2, cheie2)
    print("Decriptare :", d2)
    print("Verificare :", "OK" if d2 == normalizare(mesaj2) else "ESEC")

    print("\n--- Influenta lungimii cheii (spatiul de chei) ---")
    for L in (5, 7, 10):
        print("  lungime cheie %2d -> 31^%d = %d chei posibile" % (L, L, 31 ** L))

    print("\n--- Cazuri de eroare ---")
    for t in ("Mesaj 123", "Test!"):
        ok, err = valideaza_text(t)
        print("  text %r -> %s" % (t, err.replace("\n", " ") or "acceptat"))
    for k in ("abc", "crypt", ""):
        kk, err = valideaza_cheie(k)
        print("  cheie %r -> %s" % (k, err or "acceptata"))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        demo()
    else:
        meniu()
