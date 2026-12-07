# -*- coding: utf-8 -*-
"""
Lucrarea de laborator nr. 1 - Cifrul Cezar
Student: Ostrovetchii Denis

Sarcina 1.1 - cifrul Cezar pentru alfabetul limbii engleze (26 de litere).
Sarcina 1.2 - cifrul Cezar cu doua chei (k1 = deplasare, k2 = cuvant-cheie de
              minimum 7 litere care permuta alfabetul).
Sarcina 1.3 - schimbul de criptograme intre doi colegi (criptare cu cheile
              proprii, decriptare cu cheile primite).

Constrangere din enunt: NU se folosesc codificarile limbajului (ASCII/Unicode).
Toata corespondenta litera <-> numar se face prin pozitia literei in alfabetul
declarat explicit mai jos, cu ajutorul functiilor index() si [] pe siruri.
"""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LOWER = "abcdefghijklmnopqrstuvwxyz"
N = len(ALPHABET)          # 26


# ----------------------------------------------------------------------------
#  Utilitare (fara ord()/chr())
# ----------------------------------------------------------------------------
def to_upper(text):
    """Transforma literele mici in majuscule folosind doar tabelele de litere."""
    rezultat = []
    for ch in text:
        if ch in LOWER:
            rezultat.append(ALPHABET[LOWER.index(ch)])
        else:
            rezultat.append(ch)
    return "".join(rezultat)


def to_lower(text):
    rezultat = []
    for ch in text:
        if ch in ALPHABET:
            rezultat.append(LOWER[ALPHABET.index(ch)])
        else:
            rezultat.append(ch)
    return "".join(rezultat)


def elimina_spatii(text):
    """Elimina spatiile (inainte de criptare, conform enuntului)."""
    return "".join(ch for ch in text if ch != " ")


def valideaza_text(text):
    """
    Verifica daca textul contine doar litere A..Z, a..z si spatii.
    Returneaza (True, '') sau (False, mesaj_cu_diapazonul_corect).
    """
    for ch in text:
        if ch == " ":
            continue
        if ch not in ALPHABET and ch not in LOWER:
            return (False,
                    "Eroare: caracterul %r nu este permis.\n"
                    "Valorile admise pentru text sunt intre 'A' si 'Z' "
                    "sau intre 'a' si 'z'." % ch)
    return (True, "")


def valideaza_cheie_intreg(valoare):
    """Cheia Cezar trebuie sa fie un intreg intre 1 si 25."""
    try:
        k = int(valoare)
    except ValueError:
        return None, "Eroare: cheia trebuie sa fie un numar intreg."
    if k < 1 or k > N - 1:
        return None, ("Eroare: cheia trebuie sa fie cuprinsa intre 1 si 25 "
                      "(ati introdus %d)." % k)
    return k, ""


# ----------------------------------------------------------------------------
#  Sarcina 1.1 - cifrul Cezar clasic
# ----------------------------------------------------------------------------
def criptare_cezar(text, k):
    """c = (x + k) mod 26, unde x este pozitia literei in alfabet."""
    if k < 1 or k > N - 1:
        raise ValueError("Cheia trebuie sa fie intre 1 si 25.")
    text = elimina_spatii(to_upper(text))
    rezultat = []
    for ch in text:
        if ch in ALPHABET:
            x = ALPHABET.index(ch)              # codificarea literei: 0..25
            y = (x + k) % N
            rezultat.append(ALPHABET[y])
        else:
            rezultat.append(ch)                 # alte caractere raman neschimbate
    return "".join(rezultat)


def decriptare_cezar(criptograma, k):
    """m = (y - k) mod 26."""
    if k < 1 or k > N - 1:
        raise ValueError("Cheia trebuie sa fie intre 1 si 25.")
    criptograma = elimina_spatii(to_upper(criptograma))
    rezultat = []
    for ch in criptograma:
        if ch in ALPHABET:
            y = ALPHABET.index(ch)
            x = (y - k) % N
            rezultat.append(ALPHABET[x])
        else:
            rezultat.append(ch)
    return "".join(rezultat)


def fortare_bruta(criptograma):
    """Incearca toate cele 25 de chei (atac exhaustiv) - justifica 1.2."""
    return [(k, decriptare_cezar(criptograma, k)) for k in range(1, N)]


# ----------------------------------------------------------------------------
#  Sarcina 1.2 - cifrul Cezar cu doua chei (permutare + deplasare)
# ----------------------------------------------------------------------------
def valideaza_cheie2(valoare):
    """
    Cheia 2: doar litere ale alfabetului latin, lungime >= 7.
    """
    if not isinstance(valoare, str) or valoare == "":
        return None, "Eroare: cheia 2 nu poate fi vida."
    for ch in valoare:
        if ch not in ALPHABET and ch not in LOWER:
            return None, ("Eroare: cheia 2 trebuie sa contina doar litere ale "
                          "alfabetului latin (A..Z, a..z).")
    if len(valoare) < 7:
        return None, ("Eroare: lungimea cheii 2 trebuie sa fie de minimum 7 "
                      "litere (ati introdus %d)." % len(valoare))
    return to_upper(valoare), ""


def alfabet_permutat(cheie2):
    """
    Construieste alfabetul de criptare: literele cuvantului-cheie (fara
    repetitii) asezate la inceput, apoi restul alfabetului in ordine naturala.
    Exemplu: cheie2 = CRYPTOGRAPHY -> CRYPTOGAHBDEFIJKMLNQSUVWXZ
    """
    perm = []
    for ch in to_upper(cheie2):
        if ch not in perm:
            perm.append(ch)
    for ch in ALPHABET:
        if ch not in perm:
            perm.append(ch)
    return "".join(perm)


def criptare_cezar_permutare(text, k1, cheie2):
    """
    Pasul 1: fiecarei litere i se atribuie pozitia din alfabetul permutat.
    Pasul 2: se aplica deplasarea Cezar cu k1 peste acest alfabet.
    """
    if k1 < 1 or k1 > N - 1:
        raise ValueError("Cheia k1 trebuie sa fie intre 1 si 25.")
    perm = alfabet_permutat(cheie2)
    text = elimina_spatii(to_upper(text))
    rezultat = []
    for ch in text:
        if ch in ALPHABET:
            poz = perm.index(ch)               # codificare in noul alfabet
            rezultat.append(perm[(poz + k1) % N])
        else:
            rezultat.append(ch)
    return "".join(rezultat)


def decriptare_cezar_permutare(criptograma, k1, cheie2):
    if k1 < 1 or k1 > N - 1:
        raise ValueError("Cheia k1 trebuie sa fie intre 1 si 25.")
    perm = alfabet_permutat(cheie2)
    criptograma = elimina_spatii(to_upper(criptograma))
    rezultat = []
    for ch in criptograma:
        if ch in perm:
            poz = perm.index(ch)
            rezultat.append(perm[(poz - k1) % N])
        else:
            rezultat.append(ch)
    return "".join(rezultat)


def tabel_permutare(cheie2, k1):
    """Tabelul de criptare (ca tabelul 2 din enunt), pentru afisare."""
    perm = alfabet_permutat(cheie2)
    deplasat = "".join(perm[(i + k1) % N] for i in range(N))
    return perm, deplasat


# ----------------------------------------------------------------------------
#  Interfata
# ----------------------------------------------------------------------------
def citeste_text(mesaj):
    while True:
        text = input(mesaj)
        ok, err = valideaza_text(text)
        if ok:
            return text
        print(err)


def citeste_cheie(mesaj):
    while True:
        k, err = valideaza_cheie_intreg(input(mesaj))
        if k is not None:
            return k
        print(err)


def citeste_cheie2(mesaj):
    while True:
        k2, err = valideaza_cheie2(input(mesaj))
        if k2 is not None:
            return k2
        print(err)


def meniu_cezar():
    print("\n--- Cifrul Cezar (o cheie) ---")
    print("1. Criptare")
    print("2. Decriptare")
    print("3. Atac exhaustiv (toate cele 25 de chei)")
    opt = input("Alegeti operatia [1/2/3]: ").strip()
    if opt == "1":
        text = citeste_text("Introduceti mesajul: ")
        k = citeste_cheie("Introduceti cheia k (1..25): ")
        print("Text normalizat (majuscule, fara spatii):", elimina_spatii(to_upper(text)))
        print("Criptograma:", criptare_cezar(text, k))
    elif opt == "2":
        text = citeste_text("Introduceti criptograma: ")
        k = citeste_cheie("Introduceti cheia k (1..25): ")
        print("Mesajul decriptat:", decriptare_cezar(text, k))
    elif opt == "3":
        text = citeste_text("Introduceti criptograma: ")
        for k, m in fortare_bruta(text):
            print("k=%2d -> %s" % (k, m))
    else:
        print("Optiune invalida.")


def meniu_cezar_permutare():
    print("\n--- Cifrul Cezar cu doua chei (permutare + deplasare) ---")
    print("1. Criptare")
    print("2. Decriptare")
    print("3. Afiseaza tabelul de criptare")
    opt = input("Alegeti operatia [1/2/3]: ").strip()
    if opt == "1":
        text = citeste_text("Introduceti mesajul: ")
        k1 = citeste_cheie("Introduceti cheia k1 (1..25): ")
        k2 = citeste_cheie2("Introduceti cheia k2 (>=7 litere): ")
        print("Alfabetul permutat:", alfabet_permutat(k2))
        print("Criptograma:", criptare_cezar_permutare(text, k1, k2))
    elif opt == "2":
        text = citeste_text("Introduceti criptograma: ")
        k1 = citeste_cheie("Introduceti cheia k1 (1..25): ")
        k2 = citeste_cheie2("Introduceti cheia k2 (>=7 litere): ")
        print("Mesajul decriptat:", decriptare_cezar_permutare(text, k1, k2))
    elif opt == "3":
        k1 = citeste_cheie("Introduceti cheia k1 (1..25): ")
        k2 = citeste_cheie2("Introduceti cheia k2 (>=7 litere): ")
        perm, dep = tabel_permutare(k2, k1)
        print("  " + " ".join("%2d" % i for i in range(N)))
        print("  " + " ".join(" %s" % c for c in perm))
        print("  " + " ".join(" %s" % c for c in dep))
    else:
        print("Optiune invalida.")


def meniu_schimb():
    """Sarcina 1.3 - schimbul de criptograme intre doi colegi."""
    print("\n--- Sarcina 1.3: schimb de criptograme intre colegi ---")
    print("Pasul A (studentul A cripteaza mesajul propriu, 7-10 simboluri)")
    mesaj_a = citeste_text("Mesajul lui A: ")
    k1 = citeste_cheie("Cheia k1 a lui A (1..25): ")
    k2 = citeste_cheie2("Cheia k2 a lui A (>=7 litere): ")
    criptograma = criptare_cezar_permutare(mesaj_a, k1, k2)
    print("Criptograma trimisa lui B:", criptograma)
    print("Cheile transmise: k1=%d, k2=%s" % (k1, k2))

    print("\nPasul B (studentul B decripteaza cu cheile primite)")
    primit = citeste_text("Criptograma primita de B: ")
    k1_b = citeste_cheie("Cheia k1 primita: ")
    k2_b = citeste_cheie2("Cheia k2 primita: ")
    decodat = decriptare_cezar_permutare(primit, k1_b, k2_b)
    print("Mesajul obtinut de B:", decodat)
    if decodat == elimina_spatii(to_upper(mesaj_a)):
        print("VERIFICARE: mesajul coincide cu originalul lui A.")
    else:
        print("VERIFICARE: mesajul NU coincide (chei sau criptograma gresite).")


def demo():
    """Ruleaza exemplele din enunt (folosite si in raport)."""
    print("=" * 70)
    print("DEMO - exemplele din enuntul lucrarii")
    print("=" * 70)

    print("\n[1.1] m = 'cifrul cezar', k = 3")
    c = criptare_cezar("cifrul cezar", 3)
    print("     text normalizat:", elimina_spatii(to_upper("cifrul cezar")))
    print("     c =", c)
    print("     d(c) =", decriptare_cezar(c, 3))

    print("\n[1.1] Verificarea formulei din enunt pentru k = 3:")
    for ch in "SV":
        x = ALPHABET.index(ch)
        y = (x + 3) % N
        print("     e(%s) = (%d + 3) mod 26 = %d = %s" % (ch, x, y, ALPHABET[y]))
    y = ALPHABET.index("V")
    x = (y - 3) % N
    print("     d(V) = (%d - 3) mod 26 = %d = %s" % (y, x, ALPHABET[x]))

    print("\n[1.2] m = 'BRUTE FORCE ATTACK', k1 = 17, k2 = 'cryptography'")
    c2 = criptare_cezar_permutare("BRUTE FORCE ATTACK", 17, "cryptography")
    print("     alfabet permutat:", alfabet_permutat("cryptography"))
    print("     c =", c2)
    print("     d(c) =", decriptare_cezar_permutare(c2, 17, "cryptography"))

    print("\n[1.1] Atac exhaustiv asupra criptogramei c = SILKVWFITVRKKRTB (exemplul din enunt, k = 17)")
    for k, m in fortare_bruta("SILKVWFITVRKKRTB"):
        if m == "BRUTEFORCEATTACK":
            print("     k=%2d -> %s   <-- text clar gasit" % (k, m))

    print("\n[1.2] Aceeasi criptograma, dar cu doua chei (k1=17, k2=cryptography):")
    print("     c =", c2)
    gasit = False
    for k, m in fortare_bruta(c2):
        if m == "BRUTEFORCEATTACK":
            gasit = True
    print("     atac exhaustiv cu o singura cheie ->",
          "text clar gasit" if gasit else "nici un rezultat lizibil (cifrul rezista atacului simplu)")

    import math
    print("\n[1.2] Spatiul de chei: 26! * 25 = %d" % (math.factorial(26) * 25))

    print("\n[1.3] Schimb de criptograme (simulare):")
    mesaj_a = "CRIPTOGRAFIE"[:10]
    cript = criptare_cezar_permutare(mesaj_a, 9, "denisostrovetchii")
    print("     A trimite criptograma:", cript, "(k1=9, k2=denisostrovetchii)")
    print("     B decripteaza:", decriptare_cezar_permutare(cript, 9, "denisostrovetchii"))

    print("\n[verificari] Cazuri de eroare:")
    for val in ("0", "26", "abc"):
        k, err = valideaza_cheie_intreg(val)
        print("     cheie %r -> %s" % (val, err or "acceptata"))
    for val in ("abc1", "crypt", ""):
        k2, err = valideaza_cheie2(val)
        print("     cheie2 %r -> %s" % (val, err or "acceptata"))
    for val in ("Mesaj 123", "Salut!"):
        ok, err = valideaza_text(val)
        print("     text %r -> %s" % (val, err.replace("\n", " ") or "acceptat"))


def main():
    while True:
        print("\n" + "=" * 60)
        print(" LUCRAREA DE LABORATOR NR. 1 - CIFRUL CEZAR")
        print("=" * 60)
        print("1. Cifrul Cezar (sarcina 1.1)")
        print("2. Cifrul Cezar cu doua chei (sarcina 1.2)")
        print("3. Schimb de criptograme intre colegi (sarcina 1.3)")
        print("4. Demo cu exemplele din enunt")
        print("0. Iesire")
        opt = input("Optiune: ").strip()
        if opt == "1":
            meniu_cezar()
        elif opt == "2":
            meniu_cezar_permutare()
        elif opt == "3":
            meniu_schimb()
        elif opt == "4":
            demo()
        elif opt == "0":
            print("La revedere!")
            return
        else:
            print("Optiune invalida.")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        demo()
    else:
        main()
