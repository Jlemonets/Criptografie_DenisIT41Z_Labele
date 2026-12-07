# -*- coding: utf-8 -*-
"""
Lucrarea de laborator nr. 4 - Cifruri bloc. Algoritmul DES
Student: Ostrovetchii Denis

nr_sarcina = n mod 11, cu n = 9  ->  9 mod 11 = 9  ->  SARCINA 2.9

Sarcina 2.9:
    "In runda i a algoritmului DES am obtinut Ki + E(Ri-1) = ... (48 biti).
     Sa se determine Sj(Bj) pentru un j dat."

Programul implementeaza integral algoritmul DES (pentru a putea obtine orice
Ki si orice Ri-1), afiseaza toate tabelele standard si toti pasii intermediari,
si rezolva apoi sarcina 2.9 pentru un j ales de utilizator.

Datele de intrare pot fi introduse de la tastatura sau generate aleatoriu.
"""

import random

# ---------------------------------------------------------------------------
#  Tabelele standard ale algoritmului DES
# ---------------------------------------------------------------------------
PC1 = [
    57, 49, 41, 33, 25, 17, 9,
    1, 58, 50, 42, 34, 26, 18,
    10, 2, 59, 51, 43, 35, 27,
    19, 11, 3, 60, 52, 44, 36,
    63, 55, 47, 39, 31, 23, 15,
    7, 62, 54, 46, 38, 30, 22,
    14, 6, 61, 53, 45, 37, 29,
    21, 13, 5, 28, 20, 12, 4,
]

PC2 = [
    14, 17, 11, 24, 1, 5,
    3, 28, 15, 6, 21, 10,
    23, 19, 12, 4, 26, 8,
    16, 7, 27, 20, 13, 2,
    41, 52, 31, 37, 47, 55,
    30, 40, 51, 45, 33, 48,
    44, 49, 39, 56, 34, 53,
    46, 42, 50, 36, 29, 32,
]

SHIFT = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]

IP = [
    58, 50, 42, 34, 26, 18, 10, 2,
    60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6,
    64, 56, 48, 40, 32, 24, 16, 8,
    57, 49, 41, 33, 25, 17, 9, 1,
    59, 51, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5,
    63, 55, 47, 39, 31, 23, 15, 7,
]

IP_INV = [
    40, 8, 48, 16, 56, 24, 64, 32,
    39, 7, 47, 15, 55, 23, 63, 31,
    38, 6, 46, 14, 54, 22, 62, 30,
    37, 5, 45, 13, 53, 21, 61, 29,
    36, 4, 44, 12, 52, 20, 60, 28,
    35, 3, 43, 11, 51, 19, 59, 27,
    34, 2, 42, 10, 50, 18, 58, 26,
    33, 1, 41, 9, 49, 17, 57, 25,
]

E = [
    32, 1, 2, 3, 4, 5,
    4, 5, 6, 7, 8, 9,
    8, 9, 10, 11, 12, 13,
    12, 13, 14, 15, 16, 17,
    16, 17, 18, 19, 20, 21,
    20, 21, 22, 23, 24, 25,
    24, 25, 26, 27, 28, 29,
    28, 29, 30, 31, 32, 1,
]

P = [
    16, 7, 20, 21,
    29, 12, 28, 17,
    1, 15, 23, 26,
    5, 18, 31, 10,
    2, 8, 24, 14,
    32, 27, 3, 9,
    19, 13, 30, 6,
    22, 11, 4, 25,
]

SBOX = [
    # S1
    [[14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
     [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
     [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
     [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13]],
    # S2
    [[15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10],
     [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
     [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15],
     [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9]],
    # S3
    [[10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8],
     [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
     [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
     [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12]],
    # S4
    [[7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15],
     [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
     [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4],
     [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14]],
    # S5
    [[2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9],
     [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
     [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14],
     [11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3]],
    # S6
    [[12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11],
     [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
     [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6],
     [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13]],
    # S7
    [[4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1],
     [13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6],
     [1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2],
     [6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12]],
    # S8
    [[13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7],
     [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
     [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8],
     [2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11]],
]


# ---------------------------------------------------------------------------
#  Functii de baza pentru siruri de biti
# ---------------------------------------------------------------------------
def hex_la_biti(hexstr):
    """'0123456789ABCDEF' -> lista de 64 de biti."""
    tabel = "0123456789ABCDEF"
    biti = []
    for ch in hexstr.upper():
        val = tabel.index(ch)              # 0..15
        biti.extend([(val >> 3) & 1, (val >> 2) & 1, (val >> 1) & 1, val & 1])
    return biti


def biti_la_hex(biti):
    tabel = "0123456789ABCDEF"
    rezultat = []
    for i in range(0, len(biti), 4):
        val = 0
        for b in biti[i:i + 4]:
            val = val * 2 + b
        rezultat.append(tabel[val])
    return "".join(rezultat)


def text_la_biti(text):
    """8 caractere ASCII -> 64 de biti."""
    if len(text) != 8:
        raise ValueError("Textul trebuie sa aiba exact 8 caractere.")
    biti = []
    for ch in text:
        cod = ord(ch)                     # aici este permisa codificarea ASCII
        for k in (7, 6, 5, 4, 3, 2, 1, 0):
            biti.append((cod >> k) & 1)
    return biti


def biti_la_text(biti):
    rezultat = []
    for i in range(0, len(biti), 8):
        cod = 0
        for b in biti[i:i + 8]:
            cod = cod * 2 + b
        rezultat.append(chr(cod))
    return "".join(rezultat)


def permuta(biti, tabel):
    """Permutare: bitul i din rezultat este bitul tabel[i]-1 din sursa."""
    return [biti[t - 1] for t in tabel]


def xor(a, b):
    return [x ^ y for x, y in zip(a, b)]


def sir(biti, grup=4):
    """Formatare lizibila: grupe de 4 sau 8 biti."""
    b = "".join(str(x) for x in biti)
    return " ".join(b[i:i + grup] for i in range(0, len(b), grup))


def sir_binar(biti):
    return "".join(str(x) for x in biti)


# ---------------------------------------------------------------------------
#  Pasul 1: generarea celor 16 subchei
# ---------------------------------------------------------------------------
def genereaza_subchei(cheie64, verbose=False):
    K_plus = permuta(cheie64, PC1)            # 56 de biti
    C = K_plus[:28]
    D = K_plus[28:]

    if verbose:
        print("\n" + "=" * 74)
        print("PASUL 1 - Generarea celor 16 subchei de 48 de biti")
        print("=" * 74)
        print("\nCheia K (64 de biti):")
        print("  ", sir(cheie64, 8))
        print("\nTabelul PC-1 (selecteaza 56 din cei 64 de biti, elimina bitii 8, 16, ..., 64):")
        afiseaza_tabel(PC1, 7)
        print("\nK+ = PC-1(K) (56 de biti):")
        print("  ", sir(K_plus, 7))
        print("\nC0 =", sir(C, 7), " (28 biti)")
        print("D0 =", sir(D, 7), " (28 biti)")

    subchei = []
    istoric = []
    for i in range(16):
        s = SHIFT[i]
        C = C[s:] + C[:s]
        D = D[s:] + D[:s]
        CD = C + D
        Ki = permuta(CD, PC2)                 # 48 de biti
        subchei.append(Ki)
        istoric.append((i + 1, s, list(C), list(D), Ki))

    if verbose:
        print("\nNumarul de deplasari la stanga pe fiecare runda:")
        print("   " + " ".join("%2d" % (i + 1) for i in range(16)))
        print("   " + " ".join("%2d" % s for s in SHIFT))
        print("\nC_i si D_i pentru toate cele 16 runde:")
        for nr, s, c, d, ki in istoric:
            print("  i=%2d (shift %d): C%02d = %s" % (nr, s, nr, sir_binar(c)))
            print("                    D%02d = %s" % (nr, sir_binar(d)))
        print("\nTabelul PC-2 (selecteaza 48 din cei 56 de biti):")
        afiseaza_tabel(PC2, 6)
        print("\nCele 16 subchei Ki (48 de biti fiecare):")
        for nr, s, c, d, ki in istoric:
            print("  K%-2d = %s" % (nr, sir(ki, 6)))
    return subchei, istoric


def afiseaza_tabel(tabel, coloane):
    for i in range(0, len(tabel), coloane):
        print("   " + " ".join("%3d" % x for x in tabel[i:i + coloane]))


# ---------------------------------------------------------------------------
#  Functia f si runda
# ---------------------------------------------------------------------------
def functia_f(R, Ki, verbose=False, runda=1):
    """
    f(R, K) = P( S1(B1) S2(B2) ... S8(B8) ), unde Bi = Ki + E(R).
    """
    ER = permuta(R, E)                        # 32 -> 48 biti
    B = xor(ER, Ki)                           # 48 biti
    iesiri = []
    detalii = []
    for j in range(8):
        Bj = B[j * 6:(j + 1) * 6]
        rand = Bj[0] * 2 + Bj[5]
        coloana = Bj[1] * 8 + Bj[2] * 4 + Bj[3] * 2 + Bj[4]
        valoare = SBOX[j][rand][coloana]
        iesire = [(valoare >> 3) & 1, (valoare >> 2) & 1, (valoare >> 1) & 1, valoare & 1]
        iesiri.extend(iesire)
        detalii.append((j + 1, Bj, rand, coloana, valoare, iesire))

    if verbose:
        print("\n  E(R%02d-1) - expandarea de la 32 la 48 de biti:" % runda)
        print("    ", sir(ER, 6))
        print("  K%d + E(R%d-1) = B1 B2 B3 B4 B5 B6 B7 B8:" % (runda, runda))
        print("    ", sir(B, 6))
        print("  Calculul cutiilor S:")
        for j, Bj, rand, col, val, out in detalii:
            print("    S%d: B%d = %s  ->  randul (b1b6) = %02d = %d, "
                  "coloana (b2b3b4b5) = %s = %2d  ->  S%d(B%d) = %2d = %s"
                  % (j, j, sir_binar(Bj), Bj[0] * 2 + Bj[5], rand,
                     sir_binar(Bj[1:5]), col, j, j, val, sir_binar(out)))
        print("  Rezultatul cutiilor S (32 de biti):")
        print("    ", sir(iesiri, 4))

    rez = permuta(iesiri, P)                  # permutarea P
    if verbose:
        print("  Dupa permutarea P (32 de biti):")
        print("    ", sir(rez, 4))
    return rez, detalii, ER, B


def des_cripteaza(bloc64, subchei, verbose=False):
    if verbose:
        print("\n" + "=" * 74)
        print("PASUL 2 - Criptarea unui bloc de 64 de biti")
        print("=" * 74)
        print("\nBlocul de intrare M (64 de biti):")
        print("  ", sir(bloc64, 8))
        print("\nTabelul IP (permutarea initiala):")
        afiseaza_tabel(IP, 8)
    IP_bloc = permuta(bloc64, IP)
    L = IP_bloc[:32]
    R = IP_bloc[32:]
    if verbose:
        print("\nDupa permutarea IP:")
        print("  ", sir(IP_bloc, 8))
        print("\nL0 =", sir(L, 8), " (32 biti)")
        print("R0 =", sir(R, 8), " (32 biti)")
        print("\nTabelul E (expandare 32 -> 48):")
        afiseaza_tabel(E, 6)

    istoric = []
    for i in range(16):
        f_rez, detalii, ER, B = functia_f(R, subchei[i], verbose, i + 1)
        L_nou = R
        R_nou = xor(L, f_rez)
        istoric.append((i + 1, list(L), list(R), ER, B, f_rez, list(R_nou)))
        if verbose:
            print("\n  Runda %2d: L%02d = R%02d-1" % (i + 1, i + 1, i + 1))
            print("           R%02d = L%02d-1 + f(R%02d-1, K%02d) = %s"
                  % (i + 1, i + 1, i + 1, i + 1, sir(R_nou, 4)))
        L, R = L_nou, R_nou

    if verbose:
        print("\nDupa cele 16 runde (inainte de inversarea finala):")
        print("  L16 =", sir(L, 4))
        print("  R16 =", sir(R, 4))
        print("\nTabelul IP-1 (permutarea finala):")
        afiseaza_tabel(IP_INV, 8)
    R16L16 = R + L
    criptat = permuta(R16L16, IP_INV)
    if verbose:
        print("\nR16L16 =", sir(R16L16, 8))
        print("\nBlocul criptat (64 de biti):")
        print("  ", sir(criptat, 8))
        print("\nBlocul criptat in hexazecimal: ", biti_la_hex(criptat))
    return criptat, istoric


# ---------------------------------------------------------------------------
#  SARCINA 2.9
# ---------------------------------------------------------------------------
def sarcina_29(bits48, j, verbose=True):
    """
    Fiind dat Ki + E(Ri-1) = 48 de biti, se determina Sj(Bj) pentru j dat.
    """
    if len(bits48) != 48:
        raise ValueError("Sirul trebuie sa aiba exact 48 de biti.")
    if j < 1 or j > 8:
        raise ValueError("j trebuie sa fie intre 1 si 8.")
    Bj = bits48[(j - 1) * 6:j * 6]
    rand = Bj[0] * 2 + Bj[5]
    coloana = Bj[1] * 8 + Bj[2] * 4 + Bj[3] * 2 + Bj[4]
    valoare = SBOX[j - 1][rand][coloana]
    iesire = [(valoare >> 3) & 1, (valoare >> 2) & 1, (valoare >> 1) & 1, valoare & 1]

    if verbose:
        print("\n" + "=" * 74)
        print("SARCINA 2.9 - Determinarea lui Sj(Bj)")
        print("=" * 74)
        print("\nKi + E(Ri-1) (48 de biti), impartit in 8 grupuri de cate 6 biti:")
        print("  ", sir(bits48, 6))
        for k in range(8):
            print("    B%d = %s" % (k + 1, sir_binar(bits48[k * 6:(k + 1) * 6])))
        print("\nSe cere S%d(B%d)." % (j, j))
        print("\nTabelul S%d:" % j)
        print("        " + "".join("%4d" % c for c in range(16)))
        for r in range(4):
            print("   %d  " % r + "".join("%4d" % SBOX[j - 1][r][c] for c in range(16)))
        print("\nB%d = %s" % (j, sir_binar(Bj)))
        print("  primul si ultimul bit: b1 b6 = %d %d -> %d%d (baza 2) = %d  => randul i = %d"
              % (Bj[0], Bj[5], Bj[0], Bj[5], rand, rand))
        print("  bitii din mijloc: b2 b3 b4 b5 = %s -> %s (baza 2) = %d  => coloana j = %d"
              % (sir_binar(Bj[1:5]), sir_binar(Bj[1:5]), coloana, coloana))
        print("\n  S%d(B%d) = S%d[%d][%d] = %d (zecimal) = %s (binar, 4 biti)"
              % (j, j, j, rand, coloana, valoare, sir_binar(iesire)))
    return valoare, iesire, rand, coloana, Bj


# ---------------------------------------------------------------------------
#  Interfata
# ---------------------------------------------------------------------------
def citeste_bloc(prompt="Blocul M (16 cifre hexazecimale): "):
    while True:
        val = input(prompt).strip()
        if val.lower() == "random":
            return [random.randint(0, 1) for _ in range(64)], biti_la_hex([random.randint(0, 1) for _ in range(64)])
        if len(val) != 16 or any(c not in "0123456789ABCDEFabcdef" for c in val):
            print("  Eroare: introduceti exact 16 cifre hexazecimale (0-9, A-F) sau 'random'.")
            continue
        return hex_la_biti(val), val.upper()


def citeste_48(prompt="Sirul Ki+E(Ri-1) (48 de biti, 12 cifre hexazecimale): "):
    while True:
        val = input(prompt).strip()
        if val.lower() == "random":
            biti = [random.randint(0, 1) for _ in range(48)]
            return biti
        if len(val) == 48 and all(c in "01" for c in val):
            return [int(c) for c in val]
        if len(val) == 12 and all(c in "0123456789ABCDEFabcdef" for c in val):
            return hex_la_biti(val)
        print("  Eroare: introduceti 48 de biti (0/1) sau 12 cifre hexazecimale, ori 'random'.")
        return [random.randint(0, 1) for _ in range(48)]


def meniu():
    while True:
        print("\n" + "=" * 74)
        print(" LUCRAREA DE LABORATOR NR. 4 - ALGORITMUL DES")
        print(" Student: Ostrovetchii Denis   |   nr_sarcina = 9 mod 11 = 9 -> sarcina 2.9")
        print("=" * 74)
        print("1. Sarcina 2.9: Sj(Bj) pentru un j dat (intrare proprie sau aleatorie)")
        print("2. DES complet: subchei + criptarea unui bloc, cu toti pasii")
        print("3. Exemplele din enunt (M = 0123456789ABCDEF, K = 133457799BBCDFF1)")
        print("4. Afiseaza toate tabelele standard")
        print("0. Iesire")
        opt = input("Optiune: ").strip()

        if opt == "1":
            bloc, bloc_hex = citeste_bloc()
            cheie, cheie_hex = citeste_bloc("Cheia K (16 cifre hexazecimale): ")
            subchei, _ = genereaza_subchei(cheie)
            runda = input("Runda i (1..16): ").strip()
            try:
                runda = int(runda)
                if not 1 <= runda <= 16:
                    raise ValueError
            except ValueError:
                print("  Eroare: runda trebuie sa fie intre 1 si 16.")
                continue
            j = input("Indicele j al cutiei S (1..8): ").strip()
            try:
                j = int(j)
                if not 1 <= j <= 8:
                    raise ValueError
            except ValueError:
                print("  Eroare: j trebuie sa fie intre 1 si 8.")
                continue

            # reconstituim starea rundii i
            IP_bloc = permuta(bloc, IP)
            L, R = IP_bloc[:32], IP_bloc[32:]
            for k in range(runda - 1):
                f_rez, _, _, _ = functia_f(R, subchei[k])
                L, R = R, xor(L, f_rez)
            ER = permuta(R, E)
            B = xor(ER, subchei[runda - 1])
            print("\nBlocul M =", bloc_hex, " Cheia K =", cheie_hex, " Runda i =", runda)
            print("R%d-1 = %s" % (runda, sir(R, 4)))
            print("K%d   = %s" % (runda, sir(subchei[runda - 1], 6)))
            print("E(R%d-1) = %s" % (runda, sir(ER, 6)))
            sarcina_29(B, j)

        elif opt == "2":
            bloc, bloc_hex = citeste_bloc()
            cheie, cheie_hex = citeste_bloc("Cheia K (16 cifre hexazecimale): ")
            print("\nM =", bloc_hex, " K =", cheie_hex)
            subchei, _ = genereaza_subchei(cheie, verbose=True)
            des_cripteaza(bloc, subchei, verbose=True)

        elif opt == "3":
            demo()

        elif opt == "4":
            afiseaza_toate_tabelele()

        elif opt == "0":
            return
        else:
            print("Optiune invalida.")


def afiseaza_toate_tabelele():
    print("\nTabelul PC-1 (56 de biti):")
    afiseaza_tabel(PC1, 7)
    print("\nTabelul PC-2 (48 de biti):")
    afiseaza_tabel(PC2, 6)
    print("\nNumarul de deplasari pe runda:")
    print("   " + " ".join("%2d" % s for s in SHIFT))
    print("\nTabelul IP:")
    afiseaza_tabel(IP, 8)
    print("\nTabelul IP-1:")
    afiseaza_tabel(IP_INV, 8)
    print("\nTabelul E:")
    afiseaza_tabel(E, 6)
    print("\nTabelul P:")
    afiseaza_tabel(P, 4)
    for j in range(8):
        print("\nTabelul S%d:" % (j + 1))
        print("        " + "".join("%4d" % c for c in range(16)))
        for r in range(4):
            print("   %d  " % r + "".join("%4d" % SBOX[j][r][c] for c in range(16)))


def demo():
    """Exemplul complet din enuntul lucrarii."""
    M_hex = "0123456789ABCDEF"
    K_hex = "133457799BBCDFF1"
    print("=" * 74)
    print(" EXEMPLUL DIN ENUNT: M = %s, K = %s" % (M_hex, K_hex))
    print("=" * 74)
    bloc = hex_la_biti(M_hex)
    cheie = hex_la_biti(K_hex)
    print("\nM in binar:", sir(bloc, 8))
    print("K in binar:", sir(cheie, 8))

    subchei, _ = genereaza_subchei(cheie, verbose=True)
    criptat, istoric = des_cripteaza(bloc, subchei, verbose=True)
    print("\n" + "=" * 74)
    print(" REZULTAT: C = %s" % biti_la_hex(criptat))
    print(" Valoarea de referinta din enunt: 85E813540F0AB405")
    print(" Verificare:", "OK" if biti_la_hex(criptat) == "85E813540F0AB405" else "ESEC")
    print("=" * 74)

    print("\n" + "=" * 74)
    print(" SARCINA 2.9 - exemplu de rezolvare pentru runda 1, j = 1 si j = 5")
    print("=" * 74)
    runda = 1
    ER = istoric[runda - 1][3]
    B = istoric[runda - 1][4]
    print("Runda i = 1: E(R0) =", sir(ER, 6))
    print("K1 + E(R0)     =", sir(B, 6))
    for j in (1, 5):
        sarcina_29(B, j)


def demo_sarcina(i, j, M_hex="0123456789ABCDEF", K_hex="133457799BBCDFF1"):
    """Rezolva sarcina 2.9 pentru o runda i si o cutie S j date."""
    print("=" * 74)
    print(" SARCINA 2.9: M = %s, K = %s, runda i = %d, j = %d" % (M_hex, K_hex, i, j))
    print("=" * 74)
    bloc = hex_la_biti(M_hex)
    cheie = hex_la_biti(K_hex)
    subchei, _ = genereaza_subchei(cheie)
    IP_bloc = permuta(bloc, IP)
    L, R = IP_bloc[:32], IP_bloc[32:]
    print("\nL0 =", sir(L, 4))
    print("R0 =", sir(R, 4))
    for k in range(i - 1):
        f_rez, _, _, _ = functia_f(R, subchei[k])
        L, R = R, xor(L, f_rez)
        print("Dupa runda %2d: L%d = %s" % (k + 1, k + 1, sir(L, 4)))
        print("               R%d = %s" % (k + 1, sir(R, 4)))
    ER = permuta(R, E)
    B = xor(ER, subchei[i - 1])
    print("\nK%d = %s" % (i, sir(subchei[i - 1], 6)))
    print("E(R%d-1) = %s" % (i, sir(ER, 6)))
    print("Ki + E(Ri-1) = %s" % sir(B, 6))
    sarcina_29(B, j)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        demo()
    elif len(sys.argv) > 1 and sys.argv[1] == "--tabele":
        afiseaza_toate_tabelele()
    elif len(sys.argv) > 3 and sys.argv[1] == "--sarcina":
        demo_sarcina(int(sys.argv[2]), int(sys.argv[3]))
    else:
        meniu()
