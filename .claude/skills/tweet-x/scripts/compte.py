#!/usr/bin/env python3
"""Compte les caractères d'un post comme X : python3 compte.py post.txt (ou texte sur l'entrée standard).
X compte 1 pour les lettres latines et accents, 2 pour les emojis et les caractères CJK. Limite : 280."""
import sys, unicodedata
t = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else sys.stdin.read()
t = unicodedata.normalize("NFC", t.strip("\n"))
n = 0
for c in t:
    o = ord(c)
    if o in (0x200d, 0xfe0f) or 0x1f3fb <= o <= 0x1f3ff: continue  # liants et teintes d'emoji
    light = o <= 0x10ff or 0x2000 <= o <= 0x200d or 0x2010 <= o <= 0x201f or 0x2032 <= o <= 0x2037
    n += 1 if light else 2
print(f"{n} / 280 caractères" + ("" if n <= 280 else "  ⚠️ trop long"))
