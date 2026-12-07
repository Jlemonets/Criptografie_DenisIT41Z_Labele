# Lucrări de laborator — Criptografie

**Student:** Ostrovetchii Denis, nr. 9 în lista grupei
**Profesor:** Gorea Adela
**Grupa:** de completat

Fiecare laborator are propriul folder, cu raportul (.docx și .pdf) și programele sursă.

| Laborator | Tema | Fișiere |
|---|---|---|
| `Lab1_Cezar` | Cifrul Cezar; Cezar cu permutare | `lab1_cezar.py`, raport |
| `Lab2_Criptanaliza` | Criptanaliza cifrurilor monoalfabetice (varianta **V9**) | `lab2_analiza_frecvente.py`, `criptograma_v9.txt`, `text_clar_v9.txt`, raport |
| `Lab3_Polialfabetice` | Playfair și Vigenère pentru limba română (31 de litere) | `lab3_playfair.py`, `lab3_vigenere.py`, raport |
| `Lab4_DES` | Algoritmul DES — sarcina **2.9** (9 mod 11 = 9) | `lab4_des.py`, raport |
| `Lab5_CheiPublice` | RSA (2048 biți), ElGamal, Diffie-Hellman + AES-256 | `lab5_rsa_elgamal_dh.py`, `lab5_wolfram.wl`, raport |
| `Lab6_Hash_Semnaturi` | Semnături RSA (3072 biți) și ElGamal, hash **SHA-384** (9 mod 24 + 1 = 10) | `lab6_semnaturi.py`, `lab6_wolfram.wl`, `mesaj_lab2.txt`, raport |

## Cum se rulează programele

Toate programele sunt scrise în Python 3 și nu au dependențe externe, cu o excepție:
`lab5_rsa_elgamal_dh.py` și `lab6_semnaturi.py` folosesc `sympy` (generarea numerelor prime).

```bash
python lab1_cezar.py            # meniu interactiv
python lab1_cezar.py --demo     # exemplele din enunț

python lab2_analiza_frecvente.py

python lab3_playfair.py --demo
python lab3_vigenere.py --demo

python lab4_des.py              # meniu: sarcina 2.9, DES complet, tabele
python lab4_des.py --demo       # exemplul din enunț (M = 0123456789ABCDEF)
python lab4_des.py --sarcina 5 3   # sarcina 2.9 pentru runda i = 5, j = 3
python lab4_des.py --tabele     # toate tabelele standard DES

python lab5_rsa_elgamal_dh.py
python lab6_semnaturi.py        # citește mesajul din mesaj_lab2.txt
```

## Wolfram|Alpha / Mathematica

Laboratoarele 5 și 6 cer explicit platforma Wolfram, care nu este instalată pe acest
calculator. De aceea, în folderele respective există fișierele `.wl` cu toate comenzile
necesare (funcțiile `PowerMod`, `RandomPrime`, `RandomInteger`, `Hash`, `Encrypt`),
iar toate valorile numerice din rapoarte au fost calculate și verificate cu
implementările Python. Comenzile `.wl` pot fi rulate în
[Wolfram Cloud](https://www.wolframcloud.com) sau în Wolfram|Alpha (câte una pe rând).

## Rezultate principale

- **Lab 2:** criptograma V9 (3800 de litere) a fost spartă complet; textul clar este un
  fragment despre cifrul lui Alberti și despre *tabula recta* a lui Trithemius.
- **Lab 4:** implementarea DES a fost verificată pe exemplul din enunț —
  `M = 0123456789ABCDEF`, `K = 133457799BBCDFF1` → `C = 85E813540F0AB405`.
  Sarcina 2.9: pentru runda i = 5, j = 3 rezultă `B3 = 010100` și `S3(B3) = 12 = 1100`.
- **Lab 5:** RSA cu n de 2048 de biți, ElGamal cu p de 2048 biți și schimb Diffie-Hellman
  finalizat cu o cheie AES-256 derivată prin SHA-256.
- **Lab 6:** semnăturile RSA (n de 3072 biți) și ElGamal asupra mesajului din laboratorul 2,
  cu hash SHA-384; ambele semnături validează, iar verificarea cu un mesaj modificat eșuează.
