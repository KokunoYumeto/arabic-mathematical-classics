import sys; from fold import *
R = lambda a, b: [n for n in range(a, b + 1) if n in U]
h = lambda a, b: a * 60 + b
FIX = {('Saturn', 5): {92: h(2, 0)}, ('Jupiter', 5): {37: h(51, 2), 124: h(29, 45), 144: h(48, 4), 147: h(50, 5), 148: h(50, 42), 149: h(51, 20), 150: h(51, 57)}, ('Jupiter', 9): {119: h(10, 27)}, ('Mars', 5): {98: h(0, 40)}, ('Mars', 7): {173: h(2, 49)}, ('Venus', 5): {149: h(50, 48)},
       ('Venus', 9): {178: h(5, 8)}, ('Venus', 11): {120: h(0, 58)}}
for nm, a, b in (('Saturn', 2367, 2378), ('Jupiter', 2385, 2396), ('Mars', 2403, 2414), ('Venus', 2421, 2432), ('Mercury', 2439, 2450)):
    T = R(a, b); S = []
    for q, c in (('first', 3), ('minutes', 5), ('second', 7), ('third', 9), ('fourth', 11)):
        L = fold(nm + ', ' + q, seq(T, c, 2), fix=FIX.get((nm, c))); S += L
        if (nm, c) == ('Saturn', 5): remark(L, 92, 'Both copies have 1;30. The numbers fall evenly by 1;15 from 4;30 to 0;45, so 2;0 is meant.')
        if (nm, c) == ('Jupiter', 5):
            for i, x in ((124, '28;45'), (144, '47;4'), (147, '49;5'), (149, '50;20')): remark(L, i, 'Both copies have %s: a forgotten carry in the addition of the difference. The numbers after it are right.' % x)
            remark(L, 37, 'Both copies have 51;40. The numbers fall by 41 seconds here, which gives 51;2.')
        if (nm, c) == ('Jupiter', 9): remark(L, 119, 'Both copies have 10;23; al-Battani has 10;27 here. The letters for 3 and 7 are alike.')
        if (nm, c) == ('Mars', 5): remark(L, 98, 'Both copies have zeros; the even fall gives 0;40. The letter for 40 is a small circle too.'); remark(L, 140, 'So both copies. About 39;42 is expected.')
        if (nm, c) == ('Mars', 7): remark(L, 173, 'Both copies have 2;40, the last letter of 2;49 is lost.')
        if (nm, c) == ('Mars', 9): remark(L, 177, 'Both copies have 4;45; the even fall gives 5;45. The letters for 4 and 5 are alike.')
        if (nm, c) == ('Venus', 5): remark(L, 149, 'Both copies have 50;43; the even rise gives 50;48. The letters for 3 and 8 differ only by a dot.')
        if (nm, c) == ('Venus', 9): shifted(L, 37, 60, h(24, 38), 'In both copies the numbers from 37 to 60, the end of the page, stand one line too low, after a number 15;13 that is a double of 15;23. Al-Battani has them in the right lines. The last one, 24;38, is lost and stands here after him.'); L[35].v = h(14, 58); L[35].src = 's'; remark(L, 36, 'Both copies have 14;50; the last letter of 14;58 is lost.'); remark(L, 178, 'Both copies have 6;8; al-Battani has 5;9.')
        if (nm, c) == ('Venus', 11): remark(L, 120, 'Both copies have zeros; the numbers rise by one minute in every line.')
        if (nm, c) == ('Saturn', 9): shifted(L, 152, 180, 0, 'In both copies the numbers from 152 to 180, the end of the page, stand one line too low, after a number 3;18 that is a double of 3;19. Al-Battani has them in the right lines. At 180 the equation is zero.')
    save('equation_' + nm.lower(), S); remarks('equation_' + nm.lower())
