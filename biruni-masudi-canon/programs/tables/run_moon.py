from fold import *
R = lambda a, b: [n for n in range(a, b + 1) if n in U]
T = R(1747, 1770); D = 3600; S = []; m = lambda a: (a - 1) % 360 + 1
S += fold('Moon, first equation', seq(T, 2, 3), [lambda a: (m(a + 180), None), lambda a: (m(174 - a), 30 * D)], ring=True)
S += fold('Moon, minutes', seq(T, 5, 2), [lambda a: (m(a + 180), None), lambda a: (m(174 - a), None)], ring=True, fix={87: 3600})      # the greatest number, 60 minutes; the copies have 59;0, 59;16, and 60;0
S += fold('Moon, second equation', seq(T, 7, 3), [lambda a: (m(360 - a), 10 * D)], ring=True, fix={163: 3 * D + 25 * 60 + 45, 178: 4 * D + 47 * 60 + 8})      # uneven in both halves of the table and in both copies: the author's own numbers
S += fold('Moon, increments', seq(T, 10, 2), [lambda a: (m(360 - a), None)], ring=True)
S += fold('Moon, distance', seq(T, 12, 2), [lambda a: (m(a + 180), None), lambda a: (m(178 - a), 120 * 60)], ring=True)
save('moon_equation', S)
