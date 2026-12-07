# -*- coding: utf-8 -*-
"""
Lucrarea de laborator nr. 3 - Cifruri polialfabetice
Sarcina 3.1 - cifrul Playfair pentru limba romana (31 de litere)

Student: Ostrovetchii Denis

Alfabetul romanesc folosit (31 de litere, codificate 0..30):
    A AĂ AÂ B C D E F G H I IÎ J K L M N O P Q R S SȘ T TȚ U V W X Y Z
Matricea de criptare este 6x6 (36 de celule). Cele 5 celule ramase libere
sunt umplute cu simbolurile # $ % & * (enuntul permite acest lucru).
"""

import sys

# consola Windows trebuie fortata sa afiseze diacriticele romanesti
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stdin.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ALFABET = "AĂÂBCDEFGHIÎJKLMNOPQRSȘTȚUVWXYZ"     # 31 de litere
LITERE_MICI = "aăâbcdefghiîjklmnopqrsștțuvwxyz"
N = len(ALFABET)                                 # 31
RANDURI = 6
COLOANE = 6
UMBLE = "#$%&*"                                  # umplutura celulelor libere
SEPARATOR = "X"                                  # litera inserata intre dubluri
SEPARATOR_ALT = "Q"                              # folosita daca dublura este XX
UMBLE_FINAL = "X"                                # litera de completare la sfarsit


# ---------------------------------------------------------------------------
#  Normalizare si validare
# ---------------------------------------------------------------------------
def normalizare(text):
    """
    - literele mici devin majuscule;
    - formele cu sedila (Ş, Ţ) devin formele corecte (Ș, Ț);
    - se elimina spatiile si semnele de punctuatie.
    """
    rezultat = []
    for ch in text:
        if ch == "Ş":
            ch = "Ș"
        elif ch == "ş":
            ch = "ș"
        elif ch == "Ţ":
            ch = "Ț"
        elif ch == "ţ":
            ch = "ț"
        if ch in LITERE_MICI:
            rezultat.append(ALFABET[LITERE_MICI.index(ch)])
        elif ch in ALFABET:
            rezultat.append(ch)
        elif ch.isalpha():
            rezultat.append("\x00" + ch)          # litera straina alfabetului
    return "".join(rezultat)


def normalizare_criptograma(text):
    """
    Pentru decriptare: majuscule, fara spatii, dar PASTREAZA simbolurile de
    umplutura (# $ % & *) care pot aparea in criptograma.
    """
    rezultat = []
    for ch in text:
        if ch in (" ", "\n", "\t"):
            continue
        if ch in LITERE_MICI:
            rezultat.append(ALFABET[LITERE_MICI.index(ch)])
        elif ch == "ş":
            rezultat.append("Ș")
        elif ch == "ţ":
            rezultat.append("Ț")
        elif ch in ALFABET or ch in UMBLE:
            rezultat.append(ch)
    return "".join(rezultat)


def valideaza_text(text):
    """Accepta doar literele alfabetului romanesc (si spatii)."""
    for ch in text:
        if ch in " \t\n":
            continue
        if ch == "Ş" or ch == "ş" or ch == "Ţ" or ch == "ţ":
            continue
        if ch in LITERE_MICI or ch in ALFABET:
            continue
        return (False,
                "Eroare: caracterul %r nu este permis.\n"
                "Sunt admise doar literele alfabetului romanesc:\n"
                "  %s" % (ch, ALFABET))
    return True, ""


def valideaza_cheie(cheie):
    """Cheia: doar litere ale alfabetului romanesc, lungime >= 7."""
    if cheie == "":
        return None, "Eroare: cheia nu poate fi vida."
    for ch in cheie:
        if ch in "ŞşŢţ":
            continue
        if ch not in LITERE_MICI and ch not in ALFABET:
            return None, ("Eroare: cheia trebuie sa contina doar litere ale "
                          "alfabetului romanesc (ati introdus %r)." % ch)
    if len(cheie) < 7:
        return None, ("Eroare: lungimea cheii trebuie sa fie de minimum 7 "
                      "litere (ati introdus %d)." % len(cheie))
    return normalizare(cheie), ""


# ---------------------------------------------------------------------------
#  Construirea matricei de criptare
# ---------------------------------------------------------------------------
def construieste_matrice(cheie):
    """
    - se elimina literele repetate din cheie;
    - cheia se aseaza incepand cu coltul din stanga sus, pe linii;
    - se completeaza cu restul alfabetului in ordine;
    - celulele libere se umplu cu simbolurile din UMBLE.
    """
    secventa = []
    for ch in cheie:
        if ch not in secventa:
            secventa.append(ch)
    for ch in ALFABET:
        if ch not in secventa:
            secventa.append(ch)
    for ch in UMBLE:
        if len(secventa) < RANDURI * COLOANE:
            secventa.append(ch)
    matrice = [secventa[r * COLOANE:(r + 1) * COLOANE] for r in range(RANDURI)]
    return matrice


def afiseaza_matrice(matrice):
    print("   " + " ".join("%2d" % c for c in range(COLOANE)))
    for r, linie in enumerate(matrice):
        print("%2d " % r + " ".join("%2s" % ch for ch in linie))


def pozitia(matrice, ch):
    for r in range(RANDURI):
        for c in range(COLOANE):
            if matrice[r][c] == ch:
                return r, c
    return None


# ---------------------------------------------------------------------------
#  Pregatirea textului (pasul a)
# ---------------------------------------------------------------------------
def pregateste_text(text, pentru_criptare=True):
    """
    Impartirea in perechi:
      - literele duble se despart prin SEPARATOR (X, sau Q daca dublura e XX);
      - daca numarul de litere este impar se adauga UMBLE_FINAL.
    """
    text = normalizare(text)
    if not pentru_criptare:
        return text
    rezultat = []
    i = 0
    while i < len(text):
        rezultat.append(text[i])
        if i + 1 < len(text):
            if text[i] == text[i + 1]:
                sep = SEPARATOR_ALT if text[i] == SEPARATOR else SEPARATOR
                rezultat.append(sep)
            else:
                rezultat.append(text[i + 1])
                i += 1
        i += 1
    if len(rezultat) % 2 == 1:
        rezultat.append(UMBLE_FINAL)
    return "".join(rezultat)


def perechi(text):
    return [(text[i], text[i + 1]) for i in range(0, len(text) - 1, 2)]


# ---------------------------------------------------------------------------
#  Criptare / decriptare (pasul c)
# ---------------------------------------------------------------------------
def cripteaza_perechi(matrice, text):
    rezultat = []
    for a, b in perechi(text):
        ra, ca = pozitia(matrice, a)
        rb, cb = pozitia(matrice, b)
        if ra == rb:                       # aceeasi linie: litera din dreapta
            rezultat.append(matrice[ra][(ca + 1) % COLOANE])
            rezultat.append(matrice[rb][(cb + 1) % COLOANE])
        elif ca == cb:                     # aceeasi coloana: litera de dedesubt
            rezultat.append(matrice[(ra + 1) % RANDURI][ca])
            rezultat.append(matrice[(rb + 1) % RANDURI][cb])
        else:                              # dreptunghi: colturile opuse
            rezultat.append(matrice[ra][cb])
            rezultat.append(matrice[rb][ca])
    return "".join(rezultat)


def decripteaza_perechi(matrice, text):
    rezultat = []
    for a, b in perechi(text):
        ra, ca = pozitia(matrice, a)
        rb, cb = pozitia(matrice, b)
        if ra == rb:
            rezultat.append(matrice[ra][(ca - 1) % COLOANE])
            rezultat.append(matrice[rb][(cb - 1) % COLOANE])
        elif ca == cb:
            rezultat.append(matrice[(ra - 1) % RANDURI][ca])
            rezultat.append(matrice[(rb - 1) % RANDURI][cb])
        else:
            rezultat.append(matrice[ra][cb])
            rezultat.append(matrice[rb][ca])
    return "".join(rezultat)


def grupeaza(text, marime=2):
    return " ".join(text[i:i + marime] for i in range(0, len(text), marime))


def criptare_playfair(text, cheie):
    matrice = construieste_matrice(cheie)
    pregatit = pregateste_text(text, True)
    criptograma = cripteaza_perechi(matrice, pregatit)
    return criptograma, pregatit, matrice


def decriptare_playfair(criptograma, cheie):
    matrice = construieste_matrice(cheie)
    text = normalizare_criptograma(criptograma)
    if len(text) % 2 == 1:
        raise ValueError("Criptograma trebuie sa aiba un numar par de simboluri.")
    return decripteaza_perechi(matrice, text), matrice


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
        print(" CIFRUL PLAYFAIR - alfabetul romanesc (31 de litere)")
        print("=" * 64)
        print("1. Criptare")
        print("2. Decriptare")
        print("3. Afiseaza matricea de criptare pentru o cheie")
        print("4. Demo cu exemple")
        print("0. Iesire")
        opt = input("Optiune: ").strip()
        if opt == "1":
            text = citeste_text("Introduceti mesajul: ")
            cheie = citeste_cheie("Introduceti cheia (>=7 litere): ")
            criptograma, pregatit, matrice = criptare_playfair(text, cheie)
            print("\nMatricea de criptare:")
            afiseaza_matrice(matrice)
            print("\nText pregatit pentru criptare (perechi):", grupeaza(pregatit))
            print("Criptograma:", grupeaza(criptograma))
        elif opt == "2":
            criptograma = citeste_text("Introduceti criptograma: ")
            cheie = citeste_cheie("Introduceti cheia (>=7 litere): ")
            text, matrice = decriptare_playfair(criptograma, cheie)
            print("\nMatricea de criptare:")
            afiseaza_matrice(matrice)
            print("\nMesajul decriptat (fara spatii):", text)
            print("Observatie: adaugarea spatiilor intre cuvinte se face manual.")
        elif opt == "3":
            cheie = citeste_cheie("Introduceti cheia (>=7 litere): ")
            afiseaza_matrice(construieste_matrice(cheie))
        elif opt == "4":
            demo()
        elif opt == "0":
            return
        else:
            print("Optiune invalida.")


def demo():
    print("=" * 64)
    print(" DEMO - cifrul Playfair, alfabetul romanesc")
    print("=" * 64)

    cheie = "CRIPTOGRAFIE"
    mesaj = "UNIVERSITATEA DE STAT DIN MOLDOVA"
    print("\nCheia:", cheie)
    print("Mesajul:", mesaj)
    criptograma, pregatit, matrice = criptare_playfair(mesaj, cheie)
    print("\n1) Matricea de criptare 6x6:")
    afiseaza_matrice(matrice)
    print("\n2) Textul pregatit (dubluri despartite prin X, completare cu X):")
    print("   ", grupeaza(pregatit))
    print("\n3) Criptograma:")
    print("   ", grupeaza(criptograma))
    decodat, _ = decriptare_playfair(criptograma, cheie)
    print("\n4) Decriptarea criptogramei:", decodat)
    print("   Verificare:", "OK" if decodat == pregatit else "ESEC")

    print("\n--- Verificari pe mesaje scurte ---")
    for m in ("ANA", "MAMA", "COPAC", "SCOALA", "TARĂ", "ROMÂNIA", "ŞTIINŢĂ"):
        c, p, _ = criptare_playfair(m, cheie)
        d, _ = decriptare_playfair(c, cheie)
        print("  %-10s -> pregatit %-10s -> criptograma %-12s -> decriptat %-10s %s"
              % (m, grupeaza(p), grupeaza(c), d, "OK" if d == p else "ESEC"))

    print("\n--- Cazuri de eroare ---")
    for t in ("Mesaj 123", "Test!"):
        ok, err = valideaza_text(t)
        print("  text %r -> %s" % (t, err.replace("\n", " ") or "acceptat"))
    for k in ("abc", "crypt", ""):
        kk, err = valideaza_cheie(k)
        print("  cheie %r -> %s" % (k, err or "acceptata"))


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        demo()
    else:
        meniu()
