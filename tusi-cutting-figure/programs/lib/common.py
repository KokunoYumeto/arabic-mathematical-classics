# -*- coding: utf-8 -*-
"""C: how the LaTeX sets characters outside ASCII; pdfstr: a text for the bookmarks of a PDF."""
C = {}
for c, b in zip("āūōēĀĪŪŌĒ", "auoeAIUOE"): C[c] = r"\={%s}" % b
C["ī"] = r"\=\i"
for c, b in zip("ḥḤṣṢṭṬḍḌẓẒṇḳḲṛẸọḅạ", "hHsStTdDzZnkKrEoba"): C[c] = r"\DotB{%s}" % b
for c, b in zip("ǵǴ", "gG"): C[c] = r"\'{%s}" % b
for c, b in zip("ĕĔŏŭ", "eEou"): C[c] = r"\u{%s}" % b
C["ĭ"] = r"\u{\i}"
for c, b in zip("ṅṡġ", "nsg"): C[c] = r"\.{%s}" % b
for c, b in zip("ṯḏḎ", "tdD"): C[c] = r"\b{%s}" % b
C["ḫ"] = r"\BrB{h}"; C["Ḫ"] = r"\BrB{H}"; C["ǹ"] = r"\`{n}"; C["ǧ"] = r"\v{g}"; C["ı"] = r"\i"; C["ŋ"] = r"\ng"
C["ʿ"] = r"\textquoteleft"; C["ʾ"] = r"\textquoteright"; C["‛"] = r"\textquoteleft"; C["ʹ"] = r"\ensuremath{'}"
for c, b in zip("′″‴⁗", ("'", "''", "'''", "''''")): C[c] = r"\ensuremath{%s}" % b
C["°"] = r"\textdegree"; C["−"] = r"\ensuremath{-}"; C["×"] = r"\ensuremath{\times}"; C["±"] = r"\ensuremath{\pm}"; C["∓"] = r"\ensuremath{\mp}"; C["÷"] = r"\ensuremath{\div}"
C["·"] = r"\textperiodcentered"; C["∗"] = r"\ensuremath{\ast}"; C["†"] = r"\textdagger"; C["…"] = r"\ldots"; C["√"] = r"\ensuremath{\surd}"; C["≈"] = r"\ensuremath{\approx}"; C["≥"] = r"\ensuremath{\geq}"; C["≤"] = r"\ensuremath{\leq}"
C["⁄"] = r"\textfractionsolidus"; C["⁂"] = r"\Asterism"
for c, b in (("☾", "leftmoon"), ("☽", "rightmoon"), ("⊙", "astrosun"), ("☉", "astrosun"), ("♈", "aries"), ("♉", "taurus"), ("♊", "gemini"), ("♋", "cancer"), ("♌", "leo"), ("♍", "virgo"), ("♎", "libra"), ("♏", "scorpio"), ("♐", "sagittarius"), ("♑", "capricornus"), ("♒", "aquarius"), ("♓", "pisces"),
             ("♀", "female"), ("♂", "male"), ("♃", "jupiter"), ("♄", "saturn"), ("☿", "mercury"), ("☊", "ascnode"), ("☋", "descnode")): C[c] = r"\Ast{\%s}" % b
for c, b in zip("⁰¹²³⁴⁵⁶⁷⁸⁹ᵖᵐᵈʰˢʳᵛᵉᵗⁱⁿᵃᵒ", "0123456789pmdhsrvetinao"): C[c] = r"\textsuperscript{%s}" % b
C["ª"] = r"\textordfeminine"; C["º"] = r"\textordmasculine"
for c, b in zip("₀₁₂₃₄₅₆₇₈₉", "0123456789"): C[c] = r"\textsubscript{%s}" % b
for c, b in {"½": "12", "¼": "14", "¾": "34", "⅓": "13", "⅔": "23", "⅕": "15", "⅖": "25", "⅗": "35", "⅘": "45", "⅙": "16", "⅚": "56", "⅛": "18", "⅜": "38"}.items(): C[c] = r"\Vulg{%s}{%s}" % tuple(b)

def pdfstr(s):
    """a bookmark: characters outside ASCII in hyperref's internal notation, so that no macro is expanded in it"""
    out = []
    for ch in s:
        o = ord(ch)
        if 32 <= o < 127 and ch not in "\\{}%#$&_~^": out.append(ch)
        elif o < 256 * 8: out.append("\\8%o\\%03o" % (o >> 8, o & 255))
        else: out.append("\\9%03o\\%03o" % (o >> 8, o & 255))
    return "".join(out)
