# -*- coding: utf-8 -*-
"""
Lucrarea de laborator nr. 6 - Functii hash si semnaturi digitale
Student: Ostrovetchii Denis

Numarul de ordine: n = 9
    i = (n mod 24) + 1 = (9 mod 24) + 1 = 10  ->  functia hash SHA-384

Sarcina 2 - semnatura digitala RSA (n de minimum 3072 de biti)
Sarcina 3 - semnatura digitala ElGamal (p si g = 2 date in enunt)

Mesajul m este textul clar obtinut la lucrarea de laborator nr. 2
(varianta V9, criptanalizata prin analiza frecventelor).
"""

import os
import random
import hashlib
import sympy

random.seed(2025)          # pentru reproductibilitate

FISIER_MESAJ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mesaj_lab2.txt")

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


def citeste_mesaj():
    try:
        return open(FISIER_MESAJ, encoding="utf-8").read().strip()
    except FileNotFoundError:
        return ("Each new setting of Alberti's disk brought into play a new cipher alphabet, "
                "in which both the plaintext and the ciphertext equivalents are changed in "
                "regard to one another.")


def hash_sha384(text):
    """h = SHA-384(m), reprezentat apoi ca numar zecimal."""
    h_hex = hashlib.sha384(text.encode("utf-8")).hexdigest()
    return int(h_hex, 16), h_hex


def biti(nr):
    return nr.bit_length()


def genereaza_prim(bits, e=None):
    while True:
        p = sympy.randprime(2 ** (bits - 1), 2 ** bits)
        if e is None or sympy.gcd(p - 1, e) == 1:
            return p


# ---------------------------------------------------------------------------
#  Sarcina 2 - semnatura RSA
# ---------------------------------------------------------------------------
def semnatura_rsa(mesaj, h, h_hex):
    print("=" * 78)
    print(" SARCINA 2 - SEMNATURA DIGITALA RSA (n de minimum 3072 de biti)")
    print("=" * 78)

    print("\n1) Mesajul m (obtinut la laboratorul nr. 2)")
    print("   lungime:", len(mesaj), "caractere")
    print("   inceput:", repr(mesaj[:80] + "..."))

    print("\n2) Valoarea hash SHA-384 (functia nr. 10 din lista)")
    print("   h (hexazecimal, 96 de cifre) =", h_hex)
    print("   h (zecimal) =", h)
    print("   h are %d biti" % biti(h))

    print("\n3) Generarea cheilor RSA")
    e = 65537
    p = genereaza_prim(1536, e)
    q = genereaza_prim(1536, e)
    while q == p:
        q = genereaza_prim(1536, e)
    n = p * q
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    print("   p (1536 biti) =", p)
    print("   q (1536 biti) =", q)
    print("   n = p*q       =", n)
    print("   n are %d biti (cerinta: >= 3072)" % biti(n))
    print("   e =", e)
    print("   d = e^-1 mod phi(n) =", d)
    print("   Verificare e*d mod phi(n) =", (e * d) % phi)

    print("\n4) Semnarea: s = h^d mod n")
    s = pow(h, d, n)
    print("   s =", s)

    print("\n5) Validarea semnaturii: h' = s^e mod n")
    h2 = pow(s, e, n)
    print("   h' =", h2)
    print("   Verificare h' == h :", "OK - semnatura este valida" if h2 == h else "ESEC")

    print("\n6) Tentativa de verificare cu un mesaj modificat")
    h_alt, _ = hash_sha384(mesaj + "!")
    print("   h(mesaj modificat) =", h_alt)
    print("   h' == h(mesaj modificat) ?",
          "DA" if h2 == h_alt else "NU - semnatura nu corespunde mesajului modificat")
    return dict(p=p, q=q, n=n, e=e, d=d, s=s)


# ---------------------------------------------------------------------------
#  Sarcina 3 - semnatura ElGamal
# ---------------------------------------------------------------------------
def semnatura_elgamal(h, h_hex, p=P_ENUNT, g=G_ENUNT):
    print("\n" + "=" * 78)
    print(" SARCINA 3 - SEMNATURA DIGITALA ELGAMAL")
    print("=" * 78)

    print("\n1) Parametrii publici din enunt")
    print("   p (2048 biti) =", p)
    print("   p este prim   :", sympy.isprime(p))
    print("   g             =", g)
    print("   h = SHA-384(m) (hex) =", h_hex)

    print("\n2) Generarea cheilor")
    x = random.randrange(2, p - 2)
    y = pow(g, x, p)
    print("   x (cheia privata) =", x)
    print("   y = g^x mod p     =", y)

    print("\n3) Semnarea")
    while True:
        k = random.randrange(2, p - 2)
        if sympy.gcd(k, p - 1) == 1:
            break
    r = pow(g, k, p)
    kinv = pow(k, -1, p - 1)
    s = ((h - x * r) * kinv) % (p - 1)
    print("   k (aleatoriu, gcd(k, p-1) = 1) =", k)
    print("   gcd(k, p-1) =", sympy.gcd(k, p - 1))
    print("   r = g^k mod p          =", r)
    print("   k^-1 mod (p-1)         =", kinv)
    print("   s = (h - x*r)*k^-1 mod (p-1) =", s)
    print("   Semnatura: (r, s)")

    print("\n4) Validarea semnaturii")
    st = pow(y, r, p)
    dr = pow(r, s, p)
    stanga = (st * dr) % p
    dreapta = pow(g, h, p)
    print("   y^r * r^s mod p =", stanga)
    print("   g^h mod p       =", dreapta)
    print("   Verificare:", "OK - semnatura este valida" if stanga == dreapta else "ESEC")

    print("\n5) Tentativa de verificare cu un hash modificat")
    h_alt = h ^ 1
    print("   g^(h+1) mod p == y^r * r^s mod p ?",
          "DA" if pow(g, h_alt, p) == stanga else "NU - semnatura nu valideaza alt mesaj")
    return dict(x=x, y=y, k=k, r=r, s=s)


def main():
    mesaj = citeste_mesaj()
    h, h_hex = hash_sha384(mesaj)
    rsa = semnatura_rsa(mesaj, h, h_hex)
    elg = semnatura_elgamal(h, h_hex)

    print("\n" + "=" * 78)
    print(" REZUMAT")
    print("=" * 78)
    print(" Functia hash        : SHA-384 (i = (9 mod 24) + 1 = 10)")
    print(" h (zecimal)         :", h)
    print(" RSA n (biti)        :", biti(rsa["n"]))
    print(" Semnatura RSA       :", rsa["s"])
    print(" Semnatura ElGamal r :", elg["r"])
    print(" Semnatura ElGamal s :", elg["s"])


if __name__ == "__main__":
    main()
