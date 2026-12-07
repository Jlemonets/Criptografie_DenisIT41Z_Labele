# -*- coding: utf-8 -*-
"""
Lucrarea de laborator nr. 5 - Criptografia cu chei publice
Student: Ostrovetchii Denis

Sarcina 2.1 - RSA cu n de minimum 2048 de biti, mesajul m = "Ostrovetchii Denis"
Sarcina 2.2 - ElGamal cu p si g = 2 date in enunt, acelasi mesaj
Sarcina 3   - Schimbul de chei Diffie-Hellman intre Alisa si Bob pentru AES-256

Reprezentarea numerica a mesajului: codurile ASCII ale caracterelor se scriu in
hexazecimal, iar sirul hexazecimal se interpreteaza ca numar in baza 10
(exact cum cere enuntul).

Valorile obtinute aici sunt cele trecute in raport; fisierul .wl contine
comenzile echivalente pentru Wolfram|Alpha / Mathematica.
"""

import os
import random
import hashlib
import sympy

random.seed(2025)          # pentru reproductibilitate; se poate elimina

MESAJ = "Ostrovetchii Denis"

# p de 2048 de biti, dat in enuntul lucrarii
P_ENUNT = int(
    "3231700607131100730015351347782516336248805713348907517458843413926"
    "980683413621000279205636264016468545855635793533081692882902308057347"
    "262527355474246124574102620252791657297286270630032526342821314576693"
    "141422365422094111134862999165747826803423055308634905063555771221918"
    "789033272956969612974385624174123623722519734640269185579776797682301"
    "462539793305801522685873076119753243646747585546071504389684494036613"
    "049769781285429595865959756705128385213278446852292550456827287911372"
    "009893187395914337417583782600027803497319855206060753323412260325468"
    "4088120031105907484281003994966956119696956248629032338072839127039")
G_ENUNT = 2


# ---------------------------------------------------------------------------
#  Utilitare
# ---------------------------------------------------------------------------
def mesaj_la_numar(text):
    """text -> hexazecimal (ASCII) -> numar zecimal."""
    hexs = "".join("%02X" % ord(ch) for ch in text)
    return int(hexs, 16), hexs


def numar_la_mesaj(nr):
    """numar zecimal -> hexazecimal -> text ASCII."""
    hexs = "%X" % nr
    if len(hexs) % 2:
        hexs = "0" + hexs
    return bytes.fromhex(hexs).decode("ascii", errors="replace"), hexs


def biti(nr):
    return nr.bit_length()


def genereaza_prim(bits, e=None):
    """Genereaza un numar prim cu exact `bits` biti."""
    while True:
        p = sympy.randprime(2 ** (bits - 1), 2 ** bits)
        if e is None or sympy.gcd(p - 1, e) == 1:
            return p


# ---------------------------------------------------------------------------
#  Sarcina 2.1 - RSA
# ---------------------------------------------------------------------------
def rsa_2048(mesaj):
    print("=" * 78)
    print(" SARCINA 2.1 - ALGORITMUL RSA (n de minimum 2048 de biti)")
    print("=" * 78)

    m, hexs = mesaj_la_numar(mesaj)
    print("\n1) Reprezentarea numerica a mesajului")
    print("   m (text)      :", mesaj)
    print("   hexazecimal   :", hexs)
    print("   zecimal (m)   :", m)
    print("   lungimea lui m: %d biti" % biti(m))

    print("\n2) Generarea cheilor")
    e = 65537
    p = genereaza_prim(1024, e)
    q = genereaza_prim(1024, e)
    while q == p:
        q = genereaza_prim(1024, e)
    n = p * q
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    print("   p (1024 biti) =", p)
    print("   q (1024 biti) =", q)
    print("   n = p*q       =", n)
    print("   n are %d biti (cerinta: >= 2048)" % biti(n))
    print("   phi(n)        =", phi)
    print("   e             =", e)
    print("   d = e^-1 mod phi(n) =", d)
    print("   cheia publica : (e, n)")
    print("   cheia privata : (d, n)")
    print("   Verificare e*d mod phi(n) =", (e * d) % phi)

    print("\n3) Criptarea: c = m^e mod n")
    c = pow(m, e, n)
    print("   c =", c)

    print("\n4) Decriptarea: m' = c^d mod n")
    m2 = pow(c, d, n)
    text2, hexs2 = numar_la_mesaj(m2)
    print("   m' =", m2)
    print("   hexazecimal =", hexs2)
    print("   text =", repr(text2))
    print("   Verificare:", "OK - mesajul decriptat coincide" if m2 == m else "ESEC")
    return dict(p=p, q=q, n=n, e=e, d=d, m=m, c=c, hex=hexs)


# ---------------------------------------------------------------------------
#  Sarcina 2.2 - ElGamal
# ---------------------------------------------------------------------------
def elgamal(mesaj, p=P_ENUNT, g=G_ENUNT):
    print("\n" + "=" * 78)
    print(" SARCINA 2.2 - ALGORITMUL ELGAMAL")
    print("=" * 78)

    m, hexs = mesaj_la_numar(mesaj)
    print("\n1) Parametrii publici din enunt")
    print("   p (2048 biti) =", p)
    print("   p este prim   :", sympy.isprime(p))
    print("   g             =", g)
    print("   m (text)      :", mesaj)
    print("   m (hex)       :", hexs)
    print("   m (zecimal)   :", m)

    print("\n2) Generarea cheilor")
    x = random.randrange(2, p - 2)            # cheia privata
    y = pow(g, x, p)                          # cheia publica
    print("   x (cheia privata, aleasa aleatoriu) =", x)
    print("   y = g^x mod p (cheia publica)       =", y)

    print("\n3) Criptarea (k aleatoriu, 1 < k < p-1)")
    k = random.randrange(2, p - 2)
    c1 = pow(g, k, p)
    c2 = (m * pow(y, k, p)) % p
    print("   k  =", k)
    print("   c1 = g^k mod p        =", c1)
    print("   c2 = m * y^k mod p    =", c2)

    print("\n4) Decriptarea")
    inv = pow(pow(c1, x, p), -1, p)
    m2 = (c2 * inv) % p
    text2, hexs2 = numar_la_mesaj(m2)
    print("   (c1^x)^-1 mod p =", inv)
    print("   m' = c2 * (c1^x)^-1 mod p =", m2)
    print("   text =", repr(text2))
    print("   Verificare:", "OK - mesajul decriptat coincide" if m2 == m else "ESEC")
    return dict(x=x, y=y, k=k, c1=c1, c2=c2, m=m)


# ---------------------------------------------------------------------------
#  Sarcina 3 - Diffie-Hellman + AES-256
# ---------------------------------------------------------------------------
def diffie_hellman(p=P_ENUNT, g=G_ENUNT):
    print("\n" + "=" * 78)
    print(" SARCINA 3 - SCHIMBUL DE CHEI DIFFIE-HELLMAN (AES-256)")
    print("=" * 78)

    print("\n1) Parametrii publici comuni: p (2048 biti, din enunt) si g =", g)

    print("\n2) Cheile secrete alese aleatoriu")
    a = random.randrange(2, p - 2)
    b = random.randrange(2, p - 2)
    print("   a (Alisa) =", a)
    print("   b (Bob)   =", b)

    print("\n3) Cheile publice schimbate pe canal")
    A = pow(g, a, p)
    B = pow(g, b, p)
    print("   Alisa -> Bob: A = g^a mod p =", A)
    print("   Bob -> Alisa: B = g^b mod p =", B)

    print("\n4) Secretul comun")
    K_alisa = pow(B, a, p)
    K_bob = pow(A, b, p)
    print("   Alisa calculeaza K = B^a mod p =", K_alisa)
    print("   Bob   calculeaza K = A^b mod p =", K_bob)
    print("   Verificare:", "OK - aceeasi valoare" if K_alisa == K_bob else "ESEC")

    print("\n5) Derivarea cheii AES-256 (256 de biti)")
    hexK = "%0512X" % K_alisa
    print("   K in hexazecimal (512 cifre):", hexK)
    print("   K are %d biti" % biti(K_alisa))
    cheie_aes = hashlib.sha256(K_alisa.to_bytes(256, "big")).digest()
    print("   cheia AES-256 = SHA-256(K) =", cheie_aes.hex().upper())
    print("   lungimea cheii:", len(cheie_aes) * 8, "biti")
    return dict(a=a, b=b, A=A, B=B, K=K_alisa, aes=cheie_aes.hex().upper())


def main():
    rez = {}
    rez["rsa"] = rsa_2048(MESAJ)
    rez["elgamal"] = elgamal(MESAJ)
    rez["dh"] = diffie_hellman()

    print("\n" + "=" * 78)
    print(" REZUMAT")
    print("=" * 78)
    print(" Mesaj          :", MESAJ)
    print(" m (zecimal)    :", rez["rsa"]["m"])
    print(" RSA  n (biti)  :", biti(rez["rsa"]["n"]))
    print(" RSA  c         :", rez["rsa"]["c"])
    print(" ElGamal c1     :", rez["elgamal"]["c1"])
    print(" ElGamal c2     :", rez["elgamal"]["c2"])
    print(" DH cheie AES   :", rez["dh"]["aes"])


if __name__ == "__main__":
    main()
