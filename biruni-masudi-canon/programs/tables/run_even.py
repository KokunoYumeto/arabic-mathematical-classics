import sys; from g_even import *
R = lambda a, b: [n for n in range(a, b + 1) if n in U]
which = sys.argv[1:]
def go(k): return not which or k in which
if go('moon'):
    T = R(1747, 1770); S = []
    for nm, c, w in (('Moon, first equation', 2, 3), ('Moon, minutes', 5, 2), ('Moon, second equation', 7, 3), ('Moon, increments', 10, 2), ('Moon, distance', 12, 2)): S += even(nm, seq(T, c, w), ring=True)
    save('moon_equation', S)
if go('vel'):
    T = R(1843, 1848); S = []
    for nm, c in (('velocity of the Sun', 3), ('velocity of the Moon', 6)): S += even(nm, seq(T, c, 3, 2, 8))
    save('velocities', S)
