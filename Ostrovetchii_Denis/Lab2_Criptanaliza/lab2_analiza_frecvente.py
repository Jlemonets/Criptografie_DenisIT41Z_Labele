# -*- coding: utf-8 -*-
"""
Lucrarea de laborator nr. 2 - Criptanaliza cifrurilor monoalfabetice
Student: Ostrovetchii Denis   (varianta V9)

Programul reproduce atacul prin analiza frecventelor descris in raport:
  1. calculeaza frecventele literelor, digramele, trigramele si cuvintele scurte;
  2. aplica treptat substitutiile deduse, afisand textul partial dupa fiecare etapa;
  3. la final aplica alfabetul reconstituit si afiseaza textul clar.

Fisiere citite:  criptograma_v9.txt   (criptograma interceptata)
Fisiere scrise:  text_clar_v9.txt     (textul clar obtinut)
"""

import os
import sys
import re
from collections import Counter

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

AICI = os.path.dirname(os.path.abspath(__file__))
FISIER_CRIPT = os.path.join(AICI, "criptograma_v9.txt")
FISIER_CLAR = os.path.join(AICI, "text_clar_v9.txt")

# Alfabetul de criptare reconstituit (litera din criptograma -> litera din textul clar)
CHEIE = dict(a='b', b='q', c='f', d='u', e='j', f='y', g='n', h='c', i='r', j='g',
             k='v', l='k', m='z', n='o', o='d', p='s', q='h', r='w', s='l', t='a',
             u='p', v='e', w='t', x='i', y='x', z='m')
CHEIE = {k.upper(): v for k, v in CHEIE.items()}

# Etapele de deducere, in ordinea in care au fost facute
REPARATII = {
    "albertihere": "alberti here", "alphabetsas": "alphabets as", "alwaysoriginal": "always original",
    "anysolid": "any solid", "aparticular": "a particular", "arechanged": "are changed",
    "asthere": "as there", "atanother": "at another", "atwurzburg": "at Wurzburg",
    "butshifted": "but shifted", "bypapal": "by papal", "cipheralphabet": "cipher alphabet",
    "codegroups": "code groups", "digitsresulting": "digits resulting",
    "eachdepartment": "each department", "eachrow": "each row", "forthis": "for this",
    "hismore": "his more", "hiswork": "his work", "ifthey": "if they",
    "inalberti": "in Alberti", "inalberti's": "in Alberti's",
    "inother": "in other", "justhow": "just how", "loannistrithemii": "loannis trithemii",
    "majorpowers": "major powers", "maximilianumcaesarem": "maximilianum caesarem",
    "notchange": "not change", "ofcryptanalysis": "of cryptanalysis",
    "ofcryptography": "of cryptography", "ofwords": "of words", "permutedthe": "permuted the",
    "polyalphabeticsubstitution": "polyalphabetic substitution", "powersmade": "powers made",
    "privilegedto": "privileged to", "prodigiousaccomplishments": "prodigious accomplishments",
    "promisedand": "promised and", "representingthem": "representing them",
    "thealphabets": "the alphabets", "theappearance": "the appearance",
    "theinvention": "the invention", "theirsystems": "their systems", "themost": "the most",
    "thenadorned": "then adorned", "theninsert": "then insert", "thenumbers": "the numbers",
    "theother": "the other", "theperfect": "the perfect", "theplaintext": "the plaintext",
    "thepoint": "the point", "thesquare": "the square", "thuschanged": "thus changed",
    "variouspositions": "various positions", "waspublished": "was published",
    "westerncryptology": "western cryptology", "abenedictine": "a benedictine",
    "acollection": "a collection", "tothe": "to the",
}

ETAPE = [
    ("Etapa 1. Ipoteze pe baza frecventelor (V=E, W=T, T=A)",
     dict(V='e', W='t', T='a')),
    ("Etapa 2. Trigrama WQV = THE",
     dict(V='e', W='t', T='a', Q='h')),
    ("Etapa 3. Digramele XG = IN si NC = OF",
     dict(V='e', W='t', T='a', Q='h', X='i', G='n', N='o', C='f')),
    ("Etapa 4. Trigrama TGO = AND",
     dict(V='e', W='t', T='a', Q='h', X='i', G='n', N='o', C='f', O='d')),
    ("Etapa 5. Cuvinte de 2 litere: TP=AS, AF=BY, RV=WE",
     dict(V='e', W='t', T='a', Q='h', X='i', G='n', N='o', C='f', O='d',
          P='s', A='b', F='y', R='w')),
    ("Etapa 6. Cuvinte de 3 litere: CNI=FOR, QXZ=HIM",
     dict(V='e', W='t', T='a', Q='h', X='i', G='n', N='o', C='f', O='d',
          P='s', A='b', F='y', R='w', I='r', Z='m')),
    ("Etapa 7. Cuvinte lungi: OXPL=DISK, PQTSS=SHALL, KTIXNDP=VARIOUS, IVJTIO=REGARD, WQXP=THIS",
     dict(V='e', W='t', T='a', Q='h', X='i', G='n', N='o', C='f', O='d',
          P='s', A='b', F='y', R='w', I='r', Z='m', L='k', D='u', S='l', K='v',
          J='g', H='c')),
    ("Etapa 8. Ultimele litere: EQUIVALENTS, JUST, EXAMPLE, MANY, SUMMARIZE, POSITIONS",
     CHEIE),
]


def citeste_criptograma():
    with open(FISIER_CRIPT, encoding="utf-8") as f:
        return f.read().strip()


def aplica(criptograma, cheie):
    """Inlocuieste literele cunoscute; cele necunoscute devin '·'."""
    rezultat = []
    for ch in criptograma:
        if ch.isalpha():
            p = cheie.get(ch.upper())
            if p is None:
                rezultat.append("\u00b7")
            else:
                rezultat.append(p.upper() if ch.isupper() else p)
        else:
            rezultat.append(ch)
    return "".join(rezultat)


def raport_frecvente(criptograma):
    litere = re.sub(r"[^A-Za-z]", "", criptograma).upper()
    total = len(litere)
    print("=" * 74)
    print(" 1. FRECVENTELE LITERELOR IN CRIPTOGRAMA (total: %d litere)" % total)
    print("=" * 74)
    frecvente = Counter(litere)
    print(" %-6s %-9s %-9s" % ("litera", "apariti", "procent"))
    for ch, n in frecvente.most_common():
        print("   %s      %5d     %5.2f %%" % (ch, n, 100.0 * n / total))

    cuvinte = re.findall(r"[A-Za-z]+", criptograma)
    digrame, trigrame = Counter(), Counter()
    for w in cuvinte:
        w = w.upper()
        digrame.update(w[i:i + 2] for i in range(len(w) - 1))
        trigrame.update(w[i:i + 3] for i in range(len(w) - 2))

    print("\n Cele mai frecvente digrame:")
    print("  ", ", ".join("%s(%d)" % (d, n) for d, n in digrame.most_common(12)))
    print("\n Cele mai frecvente trigrame:")
    print("  ", ", ".join("%s(%d)" % (t, n) for t, n in trigrame.most_common(12)))

    wc = Counter(w.upper() for w in cuvinte)
    for lungime in (1, 2, 3):
        sel = [(w, n) for w, n in wc.most_common() if len(w) == lungime][:10]
        print("\n Cuvinte de %d litere: %s" % (lungime, ", ".join("%s(%d)" % x for x in sel)))


def raport_etape(criptograma):
    print("\n" + "=" * 74)
    print(" 2. SPARGEREA CRIPTOGRAMEI, PAS CU PAS")
    print("=" * 74)
    for titlu, cheie in ETAPE:
        print("\n" + titlu)
        print("-" * len(titlu))
        text = aplica(criptograma[:420], cheie)
        for i in range(0, len(text), 74):
            print("  " + text[i:i + 74])


def text_final(criptograma):
    print("\n" + "=" * 74)
    print(" 3. TEXTUL CLAR (dupa aplicarea alfabetului reconstituit)")
    print("=" * 74)
    text = aplica(criptograma, CHEIE)
    # restabilirea spatiilor pierdute la extragerea din PDF si a punctatiei lipite
    text = re.sub(r"([A-Za-z])(?=\d{2,})", lambda m: m.group(1) + " ", text)
    text = re.sub(r"([.,;:])(?=[A-Za-z])", lambda m: m.group(1) + " ", text)
    text = re.sub(r"([.,;:])(?=[\"'][A-Za-z])", lambda m: m.group(1) + " ", text)
    text = re.sub(r"(?<=[.!?])([\"'])(?=[A-Z])", lambda m: m.group(1) + " ", text)
    text = re.sub(r" (—)(?=[A-Za-z])", lambda m: m.group(1), text)
    for cheie, val in REPARATII.items():
        def repl(m, val=val):
            txt = m.group(0)
            return val[0].upper() + val[1:] if txt[:1].isupper() else val
        text = re.sub(r"(?<![A-Za-z])" + re.escape(cheie) + r"(?![A-Za-z])", repl, text, flags=re.I)
    text = re.sub(r" +", " ", text).strip()

    with open(FISIER_CLAR, "w", encoding="utf-8") as f:
        f.write(text)
    for i in range(0, len(text), 96):
        print("  " + text[i:i + 96])
    print("\n Textul a fost salvat in: %s" % FISIER_CLAR)
    return text


def main():
    criptograma = citeste_criptograma()
    print("Criptograma V9 (%d caractere) a fost citita din %s\n"
          % (len(criptograma), os.path.basename(FISIER_CRIPT)))
    raport_frecvente(criptograma)
    raport_etape(criptograma)
    text_final(criptograma)


if __name__ == "__main__":
    main()
