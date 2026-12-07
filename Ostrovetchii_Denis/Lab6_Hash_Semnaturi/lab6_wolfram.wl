(* ==========================================================================
   Lucrarea de laborator nr. 6 - Functii hash si semnaturi digitale
   Student: Ostrovetchii Denis

   n = 9 (numarul de ordine)  =>  i = (9 mod 24) + 1 = 10  =>  SHA-384
   Cod pentru Wolfram|Alpha / Wolfram Mathematica (ruleaza in Wolfram Cloud)
   ========================================================================== *)

(* mesajul m obtinut la lucrarea de laborator nr. 2 *)
msg = "Each new setting of Alberti's disk brought into play a new cipher alphabet, \
in which both the plaintext and the ciphertext equivalents are changed in regard \
to one another.";

(* valoarea hash SHA-384, ca numar intreg *)
h = Hash[msg, "SHA384"]
hHex = IntegerString[h, 16]
Length[IntegerDigits[h, 2]]          (* numarul de biti ai valorii hash *)

(* ==========================================================================
   SARCINA 2 - semnatura digitala RSA (n de minimum 3072 de biti)
   ========================================================================== *)
p = RandomPrime[{2^1535, 2^1536}];
q = RandomPrime[{2^1535, 2^1536}];
n = p*q;
Length[IntegerDigits[n, 2]]          (* 3072 *)
phi = (p - 1)*(q - 1);
e = 65537;
d = PowerMod[e, -1, phi];

s = PowerMod[h, d, n];               (* semnarea *)
PowerMod[s, e, n] == h               (* validarea: True *)

(* verificare cu mesaj modificat *)
h2 = Hash[msg <> "!", "SHA384"];
PowerMod[s, e, n] == h2              (* False *)

(* ==========================================================================
   SARCINA 3 - semnatura digitala ElGamal (p si g = 2 date in enunt)
   ========================================================================== *)
pDH = 3231700607131100730015351347782516336248805713348907517458843413926\
980683413621000279205636264016468545855635793533081692882902308057347\
262527355474246124574102620252791657297286270630032526342821314576693\
141422365422094111134862999165747826803423055308634905063555771221918\
789033272956969612974385624174123623722519734640269185579776797682301\
462539793305801522685873076119753243646747585546071504389684494036613\
049769781285429595865959756705128385213278446852292550456827287911372\
009893187395914337417583782600027803497319855206060753323412260325468\
4088120031105907484281003994966956119696956248629032338072839127039;
g = 2;

x = RandomInteger[{2, pDH - 2}];     (* cheia privata *)
y = PowerMod[g, x, pDH];             (* cheia publica *)

k = RandomInteger[{2, pDH - 2}];     (* gcd(k, p-1) trebuie sa fie 1 *)
While[GCD[k, pDH - 1] =!= 1, k = RandomInteger[{2, pDH - 2}]];
r = PowerMod[g, k, pDH];
sEl = Mod[(h - x*r)*PowerMod[k, -1, pDH - 1], pDH - 1];

(* validarea semnaturii (r, sEl) *)
Mod[PowerMod[y, r, pDH]*PowerMod[r, sEl, pDH], pDH] == PowerMod[g, h, pDH]

(* verificare cu un alt hash *)
Mod[PowerMod[y, r, pDH]*PowerMod[r, sEl, pDH], pDH] == PowerMod[g, h + 1, pDH]
