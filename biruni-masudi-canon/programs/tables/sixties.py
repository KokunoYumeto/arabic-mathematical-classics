import contextlib, io, collections
with contextlib.redirect_stdout(io.StringIO()):
    import runpy; G = runpy.run_path('g_linear.py', run_name='__main__')
ALL, split = G['ALL'], G['split']; ONE = 60 ** 6; c = collections.Counter(); ex = collections.defaultdict(list)
for name, L in ALL.items():
    for s in L:
        t = s.v // ONE      # true degrees
        for w, x in (('print', s.pv), ('manuscript', s.mv)):
            if x is None: continue
            d = x // ONE; c[(w, 'degrees right' if d == t else 'degrees wrong')] += 1
            if t >= 300 and t < 360: c[(w, name, '300 to 359', 'right' if d == t else 'less 240' if d == t - 240 else 'other')] += 1
            if d != t: ex[(w, name)].append((s.n, s.k, t, d, d - t))
for k, v in sorted(c.items(), key=str): print(k, v)
for k, v in ex.items(): print(k, v)
