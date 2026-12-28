# -*- coding: utf-8 -*-
"""His main theorems in the notation of today: (page of the print, English name, formula, Arabic name), and a check of every formula on 400 random figures.   python -B -X utf8 theorems.py
Plane and spherical figure: D on AB, E on AG, Z where BE and GD cross. Triangle of Book Five: right angle at B. Radius 1.      Claude Opus 5.6 at effort max, 28 December 2026"""
T = [
 ('I', [(3, 'Compounding', r'\frac AB=\frac AG\cdot\frac GB', 'تأليف النسبة'),
        (9, 'The six magnitudes', r'\frac AB=\frac GD\cdot\frac EW\ \Longleftrightarrow\ ADW=BGE', 'المقادير الستة'),
        (12, 'One of the ratios that go with it', r'\frac AG=\frac BD\cdot\frac EW=\frac BW\cdot\frac ED', 'إحدى النسب المتلازمة')]),
 ('II', [(30, 'First claim: Ptolemy’s separation', r'\frac{BD}{DA}=\frac{BZ}{ZE}\cdot\frac{EG}{GA}', 'الدعوى الأولى: تفصيل بطلميوس'),
         (45, 'Ptolemy’s composition', r'\frac{BA}{AD}=\frac{BE}{EZ}\cdot\frac{ZG}{GD}', 'تركيب بطلميوس'),
         (32, 'Second claim', r'\frac{AB}{BE}=\frac{AD}{DG}\cdot\frac{GZ}{ZE}', 'الدعوى الثانية'),
         (33, 'Third claim', r'\frac{AB}{GZ}=\frac{AE}{DZ}\cdot\frac{DB}{GE}', 'الدعوى الثالثة')]),
 ('III', [(47, 'The chord BG, cut in E by the diameter through A', r'\frac{BE}{EG}=\frac{\sin BA}{\sin AG}', 'وتر [BG] يقطعه القطر المار بنقطة [A] على [E]'),
          (53, 'The foot D of the perpendicular from A', r'BD=\frac{BA^2+BG^2-AG^2}{2\,BG}', 'مسقط العمود من [A]، وهو [D]'),
          (53, 'Sine theorem in the plane', r'\frac{AB}{AG}=\frac{\sin G}{\sin B}', 'قانون الجيوب في السطح المستوي'),
          (56, 'Two arcs from their sum and the ratio of their sines', r'\frac{\tan\frac12(BA-AG)}{\tan\frac12(BA+AG)}=\frac{\sin BA-\sin AG}{\sin BA+\sin AG}', 'معرفة قوسين من مجموعهما ونسبة جيبيهما')]),
 ('IV', [(65, 'Separation on the sphere', r'\frac{\sin BD}{\sin DA}=\frac{\sin BZ}{\sin ZE}\cdot\frac{\sin EG}{\sin GA}', 'التفصيل على الكرة'),
         (70, 'Composition on the sphere', r'\frac{\sin BA}{\sin AD}=\frac{\sin BE}{\sin EZ}\cdot\frac{\sin ZG}{\sin GD}', 'التركيب على الكرة')]),
 ('V', [(108, 'The figure that suffices, for every triangle', r'\frac{\sin AB}{\sin G}=\frac{\sin BG}{\sin A}=\frac{\sin GA}{\sin B}', 'الشكل المغني في كل مثلث'),
        (122, 'Its first branch', r'\cos AG=\cos AB\cdot\cos BG', 'فرعه الأول'),
        (124, 'Its second branch', r'\cos A=\cos BG\cdot\sin G', 'فرعه الثاني'),
        (127, 'The shadows of an arc and its complement', r'\tan x\cdot\tan(90^\circ-x)=1', 'ظل القوس وظل تمامها'),
        (126, 'The shadow figure', r'\sin AB=\frac{\tan BG}{\tan A}', 'الشكل الظلي'),
        (137, 'Its first branch', r'\cos A=\frac{\tan AB}{\tan AG}', 'فرعه الأول'),
        (138, 'Its second branch', r'\cos AG=\frac1{\tan A\cdot\tan G}', 'فرعه الثاني')]),
]
if __name__ == '__main__':
    import numpy as np, json; from math import sin, cos, tan, acos, pi, atan2
    rng = np.random.default_rng(1260); bad = {}
    def test(k, a, b):
        if abs(a - b) > 1e-7 * max(1, abs(a), abs(b)): bad[k] = bad.get(k, 0) + 1
    for _ in range(400):
        A, B, G = rng.random((3, 2)); s, t = .15 + .7 * rng.random(2); D = A + s * (B - A); E = A + t * (G - A); M = np.array([E - B, -(D - G)]).T; x = np.linalg.solve(M, G - B); Z = B + x[0] * (E - B); d = lambda p, q: float(np.linalg.norm(p - q))
        test('4', d(B, D) / d(D, A), d(B, Z) / d(Z, E) * d(E, G) / d(G, A)); test('5', d(B, A) / d(A, D), d(B, E) / d(E, Z) * d(Z, G) / d(G, D)); test('6', d(A, B) / d(B, E), d(A, D) / d(D, G) * d(G, Z) / d(Z, E)); test('7', d(A, B) / d(G, Z), d(A, E) / d(D, Z) * d(D, B) / d(G, E))
        ba, bg, ag = d(B, A), d(B, G), d(A, G); foot = B + np.dot(A - B, G - B) / bg ** 2 * (G - B); test('9', np.dot(A - B, G - B) / bg, (ba ** 2 + bg ** 2 - ag ** 2) / (2 * bg)); an = lambda p, q, r: acos(np.dot(q - p, r - p) / d(p, q) / d(p, r)); test('10', ba / ag, sin(an(G, A, B)) / sin(an(B, A, G)))
        a, b, g, dd, e, w = rng.random(6) + .1; b = a * dd * w / (g * e); test('2', a / b, g / dd * e / w); test('3', a / g, b / dd * e / w); test('3b', a / g, b / w * e / dd)
        p, q = .1 + 1.4 * rng.random(2); P = lambda u: np.array([cos(u), sin(u)]); a0, b0, g0 = P(0), P(p), P(-q); r = b0 + (0 - b0[1]) / (g0[1] - b0[1]) * (g0 - b0); test('8', d(b0, r) / d(r, g0), sin(p) / sin(q)); test('11', tan((p - q) / 2) / tan((p + q) / 2), (sin(p) - sin(q)) / (sin(p) + sin(q)))
        u = lambda v: v / np.linalg.norm(v); A, B, G = [u(v) for v in rng.normal(size=(3, 3))]; arc = lambda p, q: acos(max(-1, min(1, float(np.dot(p, q))))); sl = lambda p, q, t: (sin((1 - t) * arc(p, q)) * p + sin(t * arc(p, q)) * q) / sin(arc(p, q)); D, E = sl(A, B, s), sl(A, G, t); Z = u(np.cross(np.cross(B, E), np.cross(G, D))); Z = Z if np.dot(Z, B + E + G + D) > 0 else -Z
        S = lambda p, q: sin(arc(p, q))
        if abs(arc(B, Z) + arc(Z, E) - arc(B, E)) < 1e-9 and abs(arc(G, Z) + arc(Z, D) - arc(G, D)) < 1e-9: test('12', S(B, D) / S(D, A), S(B, Z) / S(Z, E) * S(E, G) / S(G, A)); test('13', S(B, A) / S(A, D), S(B, E) / S(E, Z) * S(Z, G) / S(G, D)); bad['n'] = bad.get('n', 0) + 1
        def ang(p, q, r): x1, y1 = u(q - np.dot(q, p) * p), u(r - np.dot(r, p) * p); return acos(max(-1, min(1, float(np.dot(x1, y1)))))
        al, be, ga = ang(A, B, G), ang(B, A, G), ang(G, A, B); test('14', S(A, B) / sin(ga), S(B, G) / sin(al)); test('14b', S(G, A) / sin(be), S(B, G) / sin(al))
        x, y = .1 + 1.3 * rng.random(2); B = np.array([0, 0, 1.]); A = np.array([sin(x), 0, cos(x)]); G = np.array([0, sin(y), cos(y)]); al, ga = ang(A, B, G), ang(G, A, B); ab, bg, ag = arc(A, B), arc(B, G), arc(A, G)
        test('15', cos(ag), cos(ab) * cos(bg)); test('16', cos(al), cos(bg) * sin(ga)); test('17', tan(x) * tan(pi / 2 - x), 1); test('18', sin(ab), tan(bg) / tan(al)); test('19', cos(al), tan(ab) / tan(ag)); test('20', cos(ag), 1 / tan(al) / tan(ga))
    print('spherical figures of the right form', bad.pop('n', 0), '| wrong:', bad or 'none', '| formulas', sum(len(x) for _, x in T))
    D = {b['u']: b for b in json.load(open('../tr/final.json', encoding='utf-8'))}; print({u: D[u]['page'] for u in (20, 54, 58, 69, 225, 230, 234, 286, 296, 318, 333, 342, 367, 375, 502, 509, 554, 559, 569, 570, 582, 607, 613)})
