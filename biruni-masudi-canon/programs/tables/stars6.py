import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from stars5 import *
# offset between the rank read and the place in my order
D_ = []
for i in range(1, N + 1):
    for r in RK[i]:
        a, b = lo[FIN[i]], hi[FIN[i]]
        D_.append((r, 0 if a <= r <= b else r - b if r > b else r - a, i))
D_.sort()
if __name__ == '__main__':
    print([(r, o, i, S(FIN[i])) for r, o, i in D_ if 325 <= r <= 400 and abs(o) <= 6])
