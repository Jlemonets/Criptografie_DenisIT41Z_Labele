(* ==========================================================================
   Lucrarea de laborator nr. 5 - Criptografia cu chei publice
   Student: Ostrovetchii Denis
   Cod pentru Wolfram|Alpha / Wolfram Mathematica (ruleaza in Wolfram Cloud)

   Mesajul este m = "Ostrovetchii Denis".
   In WolframAlpha se pot introduce comenzile pe rand; in Mathematica se
   executa tot fisierul.
   ========================================================================== *)

(* ---------- Reprezentarea numerica a mesajului (ASCII hex -> zecimal) ---- *)
msg = "Ostrovetchii Denis";
hexMsg = StringJoin[IntegerString[ToCharacterCode[msg], 16, 2]]
m = FromDigits[hexMsg, 16]
(* m in hexazecimal: 4F7374726F766574636869692044656E6973 *)
(* m zecimal: 6921157845435048119466028613518901589731699 *)

(* ==========================================================================
   SARCINA 2.1 - RSA cu n de minimum 2048 de biti
   ========================================================================== *)
p = RandomPrime[{2^1023, 2^1024}]
q = RandomPrime[{2^1023, 2^1024}]
n = p*q
Length[IntegerDigits[n, 2]]          (* numarul de biti ai lui n: 2048 *)
phi = (p - 1)*(q - 1)
e = 65537
d = PowerMod[e, -1, phi]             (* d = e^-1 mod phi(n) *)
(* cheia publica: {e, n}; cheia privata: {d, n} *)

(* criptare / decriptare *)
c = PowerMod[m, e, n]
mDec = PowerMod[c, d, n]
mDec == m                            (* True *)
FromCharacterCode[IntegerDigits[mDec, 256]]

(* ==========================================================================
   SARCINA 2.2 - ElGamal (p si g = 2 date in enunt)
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
Length[IntegerDigits[pDH, 2]]        (* 2048 *)

x = RandomInteger[{2, pDH - 2}];     (* cheia privata *)
y = PowerMod[g, x, pDH];             (* cheia publica *)
k = RandomInteger[{2, pDH - 2}];     (* exponent de sesiune *)
c1 = PowerMod[g, k, pDH];
c2 = Mod[m*PowerMod[y, k, pDH], pDH];
(* decriptare *)
mDec2 = Mod[c2*PowerMod[PowerMod[c1, x, pDH], -1, pDH], pDH];
mDec2 == m                           (* True *)

(* ==========================================================================
   SARCINA 3 - Schimbul de chei Diffie-Hellman pentru AES-256
   ========================================================================== *)
a = RandomInteger[{2, pDH - 2}];     (* secretul Alisei *)
b = RandomInteger[{2, pDH - 2}];     (* secretul Bobului  *)
A = PowerMod[g, a, pDH];             (* Alisa -> Bob *)
B = PowerMod[g, b, pDH];             (* Bob -> Alisa *)
KA = PowerMod[B, a, pDH];
KB = PowerMod[A, b, pDH];
KA == KB                             (* True *)

(* derivarea cheii de 256 de biti pentru AES *)
key = FromCharacterCode[IntegerDigits[Hash[IntegerString[KA], "SHA256"], 256, 32]];
StringLength[key]                    (* 32 caractere = 256 biti *)

(* demonstratie AES-256 *)
mesajAES = "Mesaj secret transmis cu AES-256";
enc = Encrypt["AES256", key, mesajAES];
Decrypt["AES256", key, enc]          (* mesajAES *)
