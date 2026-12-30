# -*- coding: utf-8 -*-
"""Decisions after the last reading of the English (ten readers, tr/last/rows_*.tsv). Called by tr/edit.py after witness/decisions.py.
MEND: all copies have a slip, the English gives what is meant, a visible note says what they have. KEEP: the English follows the copies, the remark that stood only in the list of readings becomes a visible note.
PLAIN: corrections of the English without a note.      copy_1167.py: the decisions on the copy of 1167; ARABIC and VARIANTS here: those on the copy of 1082.      Claude Opus 5.6 at effort max, 30 December 2026"""
import re
import copy_1167
MEND = [      # passage, words before, words now, note, (words the note hangs on)
 (441, 'when 12 days of Rabīʿ I had passed', 'when 12 days of Rabīʿ II had passed', 'The copies have Rabīʿ I. Wednesday, 11 Ḥazīrān, was 13 Rabīʿ II 282, and the rule in P0429 takes away 3 months and 12 days.', '12 days of Rabīʿ II'),
 (979, 'The product is the shadow of the degrees of the ecliptic', 'The product is the shadow of the complement of the degrees of the ecliptic', 'The copies leave out “of the complement.” The last ratio in P0981 has it.', 'the shadow of the complement'),
 (985, 'Divide the sine of the complement of the star’s latitude by the number kept', 'Divide the sine of the star’s latitude by the number kept', 'The copies have “the sine of the complement of the star’s latitude,” but the proof in P0987 takes the latitude itself. A reader of the copy of 1167 wrote the same above the line.'),
 (1013, 'it is impossible for the greatest altitude to be to the south', 'it is impossible for the greatest altitude to be anywhere but to the south', 'The copies have lost the words for “anywhere but.” What follows and the comparison with the equator require them.', 'anywhere but to the south'),
 (1052, 'Angle [TEK] equals the declination [AZ]', 'Angle [TEK] equals the declination [MZ]', 'The copies have [AZ]. The arc of the declination is [MZ].', 'the declination [MZ]'),
 (1052, 'to the sine of angle [KES], the complement of the altitude, is', 'to the sine of angle [KET], the declination, is', 'The copies have “angle [KES], the complement of the altitude.” The sides [ET] and [TK] belong to triangle [ETK], where [TK] lies across from [KET]; the rule in P1056 takes the declination too. In the copy of 1167 the letters [KET] are written below.', 'angle [KET], the declination'),
 (1087, 'In the second figure, where the azimuth is north', 'In the third figure, where the azimuth is north', 'The copies have “the second.” There the azimuth and the declination are on opposite sides; in the figures of the manuscripts the third has the azimuth to the north.', 'the third figure, where the azimuth is north'),
 (1102, 'toward the south if the sun is ascending, from the beginning of Capricorn to the end of Gemini, or toward the north if it is descending', 'toward the north if the sun is ascending, from the beginning of Capricorn to the end of Gemini, or toward the south if it is descending', 'The copies have the two directions the other way round. While the sun climbs toward the north, its shadow at the same altitude points farther south after noon than before, so the exit mark has to go north.', 'toward the north if the sun is ascending'),
 (1112, 'because it completes that angle to two right angles', 'because it completes that angle to a right angle', 'The copies have “to two right angles.” A latitude and its complement make one.', 'to a right angle'),
 (1145, 'to the ratio of the sine of [HT], the complement of the declination, to the sine of [TD], the latitude of the place', 'to the ratio of the sine of [TD], the latitude of the place, to the sine of [HT], the complement of the declination', 'The copies have the two terms the other way round. P1148 has them as here.', 'the ratio of the sine of [TD]'),
 (1172, 'The mean ascensions are the equation itself', 'The corrected ascensions are the equation itself', 'The copies have “the mean ascensions,” but these are zero when the azimuth’s distance is zero.'),
 (1175, 'What is left is the sine of the azimuth’s distance', 'What is left is the azimuth’s distance', 'The copies have “the sine of the azimuth’s distance.” What is left of 90 degrees is the distance itself.'),
 (1203, 'If what we are given is for the western place', 'If what we are given is for the eastern place', 'The copies have “for the western.” The subtraction carries the time from east to west, as the proof shows.'),
 (1244, 'is that of [LB], the distance, to', 'is that of [LB], the sine of the distance, to', 'The copies have only “the distance” here. In the ratio before they have “the sine of the distance.”', '[LB], the sine of the distance'),
 (1254, 'This gives the latitude of the third place', 'This gives the sine of the latitude of the third place', 'The copies leave out “the sine of”; P1256 has it.', 'the sine of the latitude of the third place'),
 (1258, 'is to the sine of angle [MBH], the third number kept', 'is to the sine of the complement of angle [MBH], the third number kept', 'The copies leave out “of the complement.” The rule in P1255 has it.', 'the sine of the complement of angle [MBH]'),
 (1369, 'by the sine of the complement of the latitude.', 'by the sine of the latitude.', 'The copies have “the sine of the complement of the latitude.” The reverse calculation and the proof take the latitude itself.', 'the sine of the latitude'),
 (1371, 'Multiply the sine of Aries by the whole sine', 'Multiply the sine of the declination of Aries by the whole sine', 'The declination at the end of Aries, [HZ] in P1377. The copies leave out “of the declination.”', 'the sine of the declination of Aries'),
 (1373, 'multiply the sine of the ascensions by', 'multiply the sine of the complement of the ascensions by', 'The copies leave out “of the complement”; P1382 has it.', 'the sine of the complement of the ascensions'),
 (1374, 'divide the sine of the amplitude of rising by the sine of the complement of the equation of the day. This gives the sine of the declination.', 'divide the sine of the complement of the amplitude of rising by the sine of the complement of the equation of the day. This gives the sine of the complement of the declination.', 'The copies leave out “of the complement” before the amplitude and before the declination. The proof in P1375 has the right ratio.', 'the sine of the complement of the amplitude of rising'),
 (1379, 'as the sine of the quadrant [EZ] is to [ZH]', 'as the sine of the quadrant [EZ] is to the sine of [ZH]', 'The copies leave out this last “the sine of.”', 'to the sine of [ZH]'),
 (1382, 'The sine of [CO] is to the quadrant [EC]', 'The sine of [CO] is to the sine of the quadrant [EC]', 'The copies leave out the second “the sine of.”', 'the sine of the quadrant [EC]'),
 (1391, 'by the amplitude of rising and divide by the versed sine', 'by the sine of the amplitude of rising and divide by the versed sine', 'The copies leave out “the sine of.”', 'the sine of the amplitude of rising'),
 (1422, 'divide the sine of the amplitude of rising by the sine of the declination', 'divide the sine of the declination by the sine of the amplitude of rising', 'The copies have the division the other way round.'),
 (1422, 'divide the sine of the amplitude of rising by the sine of the complement of the latitude', 'multiply the sine of the amplitude of rising by the sine of the complement of the latitude', 'The copies have “divide.” P1390 multiplies, as is right.'),
 (1431, 'This is therefore the sine of the complement of the declination of the parallel', 'Half of it is therefore the sine of the complement of the declination of the parallel', 'The copies leave out “half of”; P1410 has the halving.', 'Half of it'),
 (1558, 'winter and summer are equal', 'winter and spring are equal', 'The copies have “winter and summer.” Summer belongs to the shorter pair, as the next sentence and P1555 have it.'),
 (1640, 'we have the distance from the apogee', 'we have the distance of the apogee', 'That of the apogee from the beginning of Aries. The copies have “the distance from the apogee,” which is the argument, and that has been used already.'),
 (1695, 'so angle [KEG] is', 'so angle [KDG] is', 'The copies have [KEG]. The angle is what is left of [LDB], so it stands at [D], the observer.', 'angle [KDG]'),
 (1701, 'diameter [AB]', 'diameter [AG]', 'The copies have [AB]. The diameter that joins the nodes is [AG].'),
 (1701, '⟨269;42,44,17,23⟩', '⟨269;42,4,13,3⟩', 'So by subtraction, and so his share for one day, which follows, requires. The copies have ⟨269;42,44,17,23⟩.'),
 (1718, 'the moon is at the bottom of its epicycle', 'the moon is at the top of its epicycle', 'The copies have “at the bottom.” The moon is slow in the longest month, and it is slowest at the top.'),
 (1721, 'once a month in the order of the signs, while', 'once a month against the order of the signs, while', 'The copies have “in the order of the signs” for both motions. The relation to the sun’s motion that he gives below requires opposite directions.', 'once a month against the order of the signs'),
 (1722, '⟨4;53,52⟩', '⟨4;58,52⟩', 'The copies have 53 minutes. The mean place and the true place that follows require 58.'),
 (1722, '⟨7;48,3,22⟩', '⟨7;48,8,18⟩', 'So the sum of the two numbers, and so the sine that follows requires. The copies have ⟨7;48,3,22⟩, in letters of like shape.'),
 (1726, 'the sum of [TE] and [AE]', 'the sum of [TA] and [AE]', 'The copies have [TE]. The distances of [A] from the two foci are [TA] and [AE].'),
 (1729, 'Let [EB] be the line to the sun’s true place', 'Let [ZB] be the line to the sun’s true place', 'The copies have [EB]. The measured separation and the calculated one are both angles at [Z].', '[ZB]'),
 (1785, 'its calculated distance from the zenith is equal to angle [SDB]', 'its observed distance from the zenith is equal to angle [SDB]', 'The copies have “calculated.” [D] is where the observer stands; the calculated distance is the angle at [E].', 'its observed distance from the zenith'),
 (1834, '[OE] is known, and it is the distance of the sun from the earth', '[OE] is known, and with [DO] it is the distance of the sun from the earth', 'The copies leave out “with [DO].” The distance is [ED].', 'with [DO]'),
 (1834, 'So [EG], the diameter of the sun, [ED], its distance from the earth, [OF], the diameter of the moon,', 'So [EG], the radius of the sun, [ED], its distance from the earth, [OF], the radius of the moon,', 'The copies have “diameter” both times. [E] and [O] are the centers.', '[EG], the radius of the sun'),
 (1836, 'That is the ratio of [ED] to [DO]', 'That is the ratio of [EZ] to [ZD]', 'The copies have [ED] and [DO], which belong to the other ratio in P1834.', 'the ratio of [EZ] to [ZD]'),
 (1858, 'is equal to the sum of the greatest equations', 'is equal to twice the sum of the greatest equations', 'The copies leave out “twice.” The mean separation itself is that sum.', 'twice the sum'),
 (1865, 'lasts longer at the top of the epicycle and is shorter at the bottom', 'is shorter at the top of the epicycle and lasts longer at the bottom', 'The copies have the two the other way round. P1817 has them as here.', 'is shorter at the top of the epicycle'),
 (1879, 'The perpendicular drawn from [G] to [A] equals [BD]', 'The perpendicular drawn from [G] to [AB] equals [BD]', 'The copies have only [A].', 'from [G] to [AB]'),
 (1881, 'in place of the arc perpendicular to the ecliptic', 'in place of the arc perpendicular to the inclined circle', 'The copies have “the ecliptic” both times. P1879 shows which arc he replaces.', 'the arc perpendicular to the inclined circle'),
 (1891, 'equals its equation at the mean opposition', 'equals its equation at the first opposition', 'The copies have “at the mean opposition.” He compares the two ends.', 'at the first opposition'),
 (1892, 'the sun is going toward perigee at the first opposition', 'the sun is going toward apogee at the first opposition', 'The copies have “perigee.” Only on the way to apogee is the sun ahead of its mean place.', 'toward apogee'),
 (1913, 'let the offset [BG] equal [BT], the radius of the shadow.', 'let the offset [BG] equal [BT], the radius of the shadow, less the moon’s radius.', 'The copies leave out “less the moon’s radius.” Without it only about half of the moon would be covered.', 'less the moon’s radius'),
 (1916, 'exceeds the moon’s radius by [LT]', 'exceeds the moon’s diameter by [LT]', 'The copies have “radius.” [GL] alone is the radius.', 'the moon’s diameter'),
 (1933, 'its counterpart on the other side is the position at the beginning of the clearing', 'its counterpart on the other side is the position at the end of the clearing', 'The copies have “at the beginning” here and “the end” in the next place. P1934 has them right.', 'the position at the end of the clearing'),
 (1933, 'or at its counterpart, the end of the clearing', 'or at its counterpart, the beginning of the clearing', 'The copies have “the end.” What answers to the onset of totality is the moment when the moon begins to come out.', 'the beginning of the clearing'),
 (1934, 'count southward from the western intersection', 'count southward from the eastern intersection', 'The copies have “the western.” The eastern edge of the moon meets the shadow first, as he says himself.', 'the eastern intersection'),
 (1939, 'Take the square root of the sum of the two results', 'Take the square root of the difference between the two results', 'The copies have “the sum.” If \\(R\\) and \\(r\\) are the radii and \\(\\beta\\) is the moon’s latitude, the arc is \\(\\sqrt{(R+r)^2-\\beta^2}\\).', 'the difference between the two results'),
 (1946, 'nearly 2 1/20 times', 'nearly 1 1/20 times', 'The copies have 2 1/20. The moon’s parallax is about 1 degree, and what it gains in that time is small.', '1 1/20 times'),
 (1955, 'its western side starts to enter it', 'its eastern side starts to enter it', 'The copies have “its western side,” against the words that follow.', 'its eastern side'),
 (1989, 'Then angle [ABG] is right, and angle [GBA] is given by the complement of the sine of the latitude of the clime of sight', 'Then angle [BAG] is right, and angle [GBA] is the complement of the latitude of the clime of sight', 'The print has [ABG] for the right angle, the manuscript of 1108 only [AG]; both have “the complement of the sine of the latitude.”', 'angle [BAG] is right'),
 (1994, '2 minutes and 38 seconds', '2 minutes and 58 seconds', 'The copies have 38. In P1995 they have 58, and 2 minutes and 58 seconds times 60 are his 178 minutes.'),
 (2021, 'Once you know the time of true union', 'Once you know the time of mean union', 'The copies have “true.” The declinations of the two degrees are equal at the mean union (P2020), and the true one is what he wants to find.', 'the time of mean union'),
 (2037, 'with it already gone at the start', 'with it still whole at the start', 'The copies have “already gone,” faniyan; in the same letters stands baqiyan, “still there.”', 'still whole at the start'),
 (2039, 'If the arc is greater, the time of the phantom has passed; otherwise it is still to come', 'If the arc is greater, the time of the phantom is still to come; otherwise it has passed', 'The copies have the two the other way round. A greater longitude is reached later, and in that case he adds to the sun’s place at noon.', 'If the arc is greater'),
 (2088, 'In the second figure contact no longer occurs', 'In the third figure contact no longer occurs', 'The copies have “the second,” but that was the figure of the sentence before.', 'the third figure'),
 (2095, 'the difference between the complement of the latitude of the place and the greatest declination', 'the difference between the latitude of the place and the greatest declination', 'The copies have “the complement of the latitude of the place.” P2089 and P2091 take the latitude itself.'),
 (2095, 'falls short of that difference and exceeds the sum', 'falls short of that difference or exceeds the sum', 'The copies have “and.” No number is below the difference and above the sum.', 'or exceeds the sum'),
 (2226, 'the times when the sun passes them', 'the times when the star itself passes them', 'The copies have “the sun.” The exceptions that follow compare the star with its degree.'),
 (2226, 'the second and fifth conditions', 'the second and sixth conditions', 'The copies have “fifth.” Easting is the second condition and westing the sixth.'),
 (2228, 'before sunrise or sunset', 'before sunrise or after sunset', 'The copies have “before sunrise or sunset.” A star that is setting is seen after sunset.'),
 (2234, 'to the sine of the right angle [E] as', 'to the sine of angle [E] as', 'The copies have “the right angle [E].” Angle [E] is oblique; the right angle is at [K].', 'the sine of angle [E] as the sine of [KE]'),
 (2238, 'to the sine of [DH], the complement of the latitude of the place', 'to the sine of [DG], the complement of the latitude of the place', 'The copies have [DH], but [H] lies on the horizon. The complement of the latitude is the arc of the meridian.', '[DG], the complement of the latitude'),
 (2271, 'the sum of the motion of its epicycle center and the motion of the sun', 'the difference between the motion of its epicycle center and the motion of the sun', 'The copies have “the sum.” The motion of the center and that on the epicycle together make the motion of the sun.', 'the difference between the motion of its epicycle center'),
 (2295, 'The combined length of [HZ] and [TS]', 'The combined length of [HZ], [ZT], and [TS]', 'The copies leave out [ZT]. Triangle [BSH] needs the whole of [HS].'),
 (2335, 'The sides of triangle [TKE] are known', 'The angles of triangle [TKE] are known', 'The copies have “the sides,” and then the sentence says the same thing twice.'),
 (2462, 'the product of the motion in anomaly and twice the motion in longitude', 'the product of the motion in anomaly and the sum of that motion and twice the motion in longitude', 'The copies leave out “the sum of that motion and.” [HE] is [HT] plus [TE].', 'the sum of that motion and twice the motion in longitude'),
 (2498, '5 1/2 times half the earth’s diameter', '5 1/2 times the earth’s diameter', 'The copies have “half the earth’s diameter.” The calculation and P2499 take the whole.'),
 (2500, 'as [DH], Mercury’s diameter, is to', 'as [DH], half of Mercury’s diameter, is to', 'The copies leave out “half of.” The whole diameter is [HZ].', 'half of Mercury’s diameter'),
 (2510, 'whose center is the ecliptic', 'whose center is the center of the ecliptic', 'The copies leave out “the center of.”'),
 (2581, 'For the motion, divide the difference by the rate of one of the two planets', 'For the motion, multiply the time by the rate of one of the two planets', 'The copies have “divide the difference by.” That would give a time once more.', 'multiply the time by the rate'),
 (2598, 'Because angle [N] is more acute', 'Because angle [TDS] is more acute', 'The copies have a single letter, perhaps [N]; the figure has no such point.', 'angle [TDS]'),
 (2608, 'the first total is the difference between the degrees kept and the second equation, and the second total is the difference between the degrees kept and the first equation', 'the first total is the difference between the degrees kept and the first equation, and the second total is the difference between the degrees kept and the second equation', 'The copies have “second” and “first” the other way round. The first total goes with 30 parts and the second with 60.', 'the difference between the degrees kept and the first equation'),
 (2668, 'the first point reaches the position of the preceding point', 'the following point reaches the position of the preceding point', 'The copies have “the first point,” but that is the preceding one itself.', 'the following point reaches'),
]
KEEP = [      # passage, words by which the remark is found (in its English words or its text), own text or ''
 (274, 'The list that follows', ''), (307, '23/120', ''), (326, 'divisor must be 6', ''), (334, '1,144 years', ''), (350, '2 days', ''), (396, 'An offset of 15', ''), (406, '19 Mihr', ''), (406, '18 Bahman', ''), (406, 'remark of a later', ''), (412, '294', ''), (423, 'Alexander 287', ''), (444, '1001', ''),
 (494, '250', ''), (565, 'should be 620', ''), (571, 'sundown', ''), (573, '491', ''), (574, 'Friday molad', ''), (578, 'on a Saturday', ''), (580, '“full”', ''), (592, 'ADZ', ''), (602, '808', ''), (678, 'the chord of 1/4.”', ''), (721, 'half of [CB]', ''), (736, '524', ''), (752, 'to be found is [O]', ''), (770, 'is 6 degrees', ''), (838, '42 1/4', ''),
 (860, 'P0892', ''), (892, 'P0860', ''), (919, 'tangent is undefined', ''), (920, 'reverse order', ''), (985, 'What the proof compares', ''), (993, 'Adding the quarter', ''), (1077, 'فما خرج', 'He means the quotient, [SO], and not the sum or difference before it is multiplied. The test between north and south below holds for the quotient.'), (1111, 'greater altitude', ''), (1114, 'seventh figure', ''),
 (1124, 'reversed', ''), (1168, 'omits', ''), (1188, '180', ''), (1216, 'pole of the equator', ''), (1254, 'meet at the third', ''), (1452, 'ratio of the radii', ''), (1455, 'not Ghazna', ''), (1456, 'Ghazna’s parallel', ''), (1534, 'misreading', ''), (1565, 'not quite right', ''), (1575, 'half of arc [AB]', ''), (1576, 'DTA', ''), (1654, 'first equation that follows', ''),
 (1656, 'supplement', ''), (1722, '37°44', ''), (1722, 'nearest distance', ''), (1739, '[BF]', ''), (1817, 'alternative', 'The other way has dropped out of the copies: equal distances and different amounts darkened. That is Ptolemy’s first method.'), (1856, 'reversed', 'Here and at the past event the two subtractions have changed places in the copies. The next conjunction comes when the moon has covered the sun’s place less its own.'),
 (1857, 'Multiply the time', 'Here and below the copies have “divide.” The time until the event has to be multiplied by the sun’s motion.'), (1861, 'general inequality', ''), (1862, 'time correction', ''), (1906, '912', ''), (1910, 'inverse', ''), (1922, 'sagitta is different', ''), (1922, 'chord [AG] is meant', ''), (1956, 'quadrant', ''), (2008, 'lunar days', ''), (2073, '12;37', ''), (2091, 'lower bound', ''),
 (2092, 'third figure', ''), (2241, 'zero reduction', ''), (2271, 'Halfway implies', ''), (2273, 'parallel lines', ''), (2293, '1;44,24', ''), (2295, 'THL', ''), (2485, 'double negative', ''), (2495, '1,253', ''), (2495, '1,190', ''), (2606, 'base value', ''), (2670, 'reverse of the order', ''), (2684, '4th-house', ''), (2804, 'about 16', ''),
]
OWN = [
 (1637, 'the endpoints [D] and [E]', 'So all copies. With the increment, the end of the mean falls on [Z] of the drawing.'),      # passage, words of the English, note
 (266, 'the Mosul trial', 'The measurement made for al-Maʾmūn in the wilderness of Sinjār near Mosul. He describes it in P1274.'),
 (427, 'Always add 3', 'For the days it should be 2: with 3 the rule takes away a day too many in the years 1, 5, 9, and so on. For the length of Ābān 3 is right.'),
 (661, 'the anwāʾ', 'The settings of the moon’s mansions at dawn, with the weather that the Arabs tied to them. He treats them in treatise 9.'),
 (776, 'a kardaja', 'The step of the Indian tables of sines, usually 3 3/4 degrees, a 96th of the circle.'),
 (1511, 'nearly 2 1/2 minutes', 'Minutes of the day. By P1455 Rayy lies 8;5,20 times east of Baghdad, which makes only 1;21.'),
 (1512, '⟨29;52⟩', 'The numbers before it, and the 39 minutes that follow, require about ⟨29;48⟩.'),
 (1522, '⟨0;2,10,44,19⟩', 'The same calculation gives about ⟨0;2,7,47⟩ here, ⟨2;2,3⟩ for the greatest equation, and nearly the same apogee as before. The numbers he has do not go with a summer that is shorter by half a minute of the day.'),
 (1667, '⟨261;57,33,39,33⟩', 'The subtraction gives ⟨261;57,38,39,34⟩. The daily motion in P1668 was calculated with 33.'),
 (1830, '1/76', 'The numbers just given, and the rule in P1906, go with 1/77.'),
 (2307, 'counted at the center', 'An angle at the circumference has as many degrees as its arc when two right angles are counted as 360 degrees. Counted like an angle at the center, with four right angles for 360, it has half as many. Both ways of counting are Ptolemy’s.'),
 (2507, '3,270 for Brahman', 'This is the number of Brahmagupta.'),
 (2606, 'the sine of the second equation', 'The copies have “the first” here. The next sentence has it right.'),
]
PLAIN = [
 (1637, 'All that remains is to compare the endpoints of [ZE], as we said.', 'All that remains is to compare the endpoints [D] and [E], as we said.'),
 (728, 'at points [A] [B] [G] [D] [E] [W] [Z] [H] [T].', 'at points [A], [B], [G], [D], [E], [W], [Z], [H], and [T].'), (733, 'the lines [BA] [AG] [AZ] [GZ] [ZH] [HE] are all equal', 'the lines [BA], [AG], [AZ], [GZ], [ZH], and [HE] are all equal'), (761, 'join [EA] [EB] [AB], and', 'join [EA], [EB], and [AB], and'), (776, 'the chords [AE] [EH] [HB] [HA] [EB], and', 'the chords [AE], [EH], [HB], [HA], and [EB], and'),
 (903, 'the cutting figure [AG] [ZT]', 'the cutting figure [AGZT]'), (914, 'the third cutting figure, [AS] [CM]', 'the third cutting figure, [ASCM]'), (1382, 'the cutting figure [OE] [TM]', 'the cutting figure [OETM]'), (1399, 'let [AB] [GD] be the meridian', 'let [ABGD] be the meridian'), (1939, 'whose circle is [TG] [EL]', 'whose circle is [TGEL]'),
 (262, 'for that reason the horizon does not bisect it as far as the senses can tell', 'for that reason the horizon does not bisect it, and the senses can tell'),
 (397, 'There are four tables, the fourth being for days. Each unit in its second place is 60 days, each in its third is 3,600 days, and each in its fourth is 216,000 days.', 'There are four tables, the fourth being for days. Counted upward from the days, each unit in the second place is 60 days, each in the third is 3,600 days, and each in the fourth is 216,000 days.'),
 (425, 'Ērānshahr', 'Īrānshahr'), (642, 'in the language of Zoroaster’s book', 'in the language of Zarathustra’s book'),
 (564, 'the children of those who had been barred from the land, though their children had not', 'the children of those who had been barred from the land, but without the parents'),
 (730, 'Their ranks are not next to one another, so that the terms would stand in continued proportion', 'Their ranks are not next to one another, as they would have to be for the terms to stand in continued proportion'),
 (921, 'End of treatise 3', 'End of Treatise 3'), (1160, 'Each of the arcs [AMFG] is', 'Each of the arcs [AM] and [FG] is'),
 (1181, 'as the time triangle and [TKH] as the day triangle', 'as the triangle of the time and [TKH] as the triangle of the day'), (1186, 'two forms of the day triangle', 'two forms of the triangle of the day'),
 (1294, 'the Mountains of the moon', 'the Mountains of the Moon'), (1565, 'something satan cast', 'something Satan cast'),
 (1636, 'multiply the difference by 10 minutes.', 'multiply the difference by 10 minutes, that is, by 1/6.'), (1639, 'and multiply it by 10 minutes.', 'and multiply it by 10 minutes, that is, by 1/6.'),
 (1655, 'the true and mean motions are equal alike', 'the true and mean motions are alike'), (1711, 'on Monday, 28 Ābān, in the year 239', 'on Monday, the 28th of Ābān-month, in the year 239'),
 (1831, 'the diameter of the shadow is ⟨77;32,47⟩ at the top', 'the diameter of the shadow is ⟨77;32,47⟩ minutes at the top'),
 (2269, 'measured from the apparent top [H], and [M] is the bottom.', 'measured from the apparent top [H]. [M] is the bottom, opposite [Z].'),
 (2307, 'and its measure at the center [T] is half that motion', 'and counted at the center, [T], it is half that motion'), (2308, 'measures the first motion in longitude, and at the center it is half that motion', 'measures the first motion in longitude, and counted at the center it is half that motion'),
 (2593, 'since the circles of declination are horizons on that line', 'since the circles of declination are horizons on the terrestrial equator'),
 (2606, 'and 60 parts by it, and you get the sine of the first equation', 'and 60 parts by it, and you get the sine of the second equation'),
]
ARABIC = [      # passage, Arabic before, Arabic now, English before, English now (None: the English had it right), words in the list of readings, note there. From the comparison of the whole text with the copies of 1082 and 1167 (witness/whole)
 (727, 'واذا افنيت الطرق لها', 'واذا افتنت الطرق لها', 'Once we have exhausted the methods for a problem, we can handle it', 'Once there are many different methods for a problem, we can handle it', 'افتنت الطرق', 'So the copy of 1082, “have become of many kinds.” The print and the manuscript of 1108 have افنيت, “have been exhausted.”'),
 (329, 'استكثره فجعلوه من الطوفان', 'استكثره فجعله من الطوفان', 'found the number too large, so they began it from the Flood, and after that from the departure', 'found the number too large and began it from the Flood; those after him began it from the departure', 'فجعله من الطوفان ومن بعده', 'So the copy of 1082, “he began it.” The print and the manuscript of 1108 have فجعلوه, “they began it.”'),
 (330, 'غير المنسوبة', 'غير المشوبة', None, None, 'غير المشوبة', 'So the copy of 1082, “not mixed.” The print and the manuscript of 1108 have المنسوبة.'),
 (330, 'سنى احد النيرين بالاجزاء، وبحال اخرى يعود', 'سنى احد النيرين بالآخر، او بحال اخرى يعود', 'Most cycles arise by combining years of one of the two luminaries with subdivisions of time and with another condition under which', 'Most cycles arise by combining the years of one of the two luminaries with those of the other, or with another condition under which', 'سنى احد النيرين بالآخر، او بحال', 'So the copy of 1082. The print and the manuscript of 1108 have بالاجزاء, “with parts.”'),
 (332, 'واذ ذلك مقتنى', 'واذ ذلك مقتضى', None, None, 'مقتضى من الوجود', 'So the copy of 1082, “required by.” The others have مقتنى, “gained from.”'),
 (334, 'وبالسريانية كبيشيا', 'وبالسريانية كبيشتا', 'kabīshiyā in Syriac', 'kabīshtā in Syriac', 'كبيشتا', 'So the copy of 1082, with the Syriac ending. The others have كبيشيا.'),
 (334, 'وتقلد امرها بنو الس', 'وتقلد امرها بعد بنو اليس', 'and the Eleans took charge of it', 'and afterward the Eleans took charge of it', 'بعد بنو اليس', 'So the copy of 1082. The print has بعد too, the manuscript of 1108 has lost it.'),
 (335, 'باسم ملك اليوم الى يوم آخر', 'باسم ملك اليوم الى ملك آخر', 'pass to another day', 'pass to another angel', 'الى ملك آخر', 'So the print and the copy of 1082. The manuscript of 1108 (f. 17v) has يوم, “day.”'),
 (413, 'بعد تصحيح طرق المبانى', 'بعد تصحيح طرق المبادى', 'once the methods they rest on have been put right', 'once the methods for their starting points have been put right', 'طرق المبادى', 'So the copy of 1082. The others have المبانى, “the foundations.”'),
 (423, '[حصّلنا تاريخ اغسطس على ما تقدم ثم نقصنا من سنيه ثلاث مائة وثمانية فيبقى تاريخ دوقلطيانوس -]', 'جعلنا تاريخ اغسطس على ما تقدم ثم نقصنا من سنيه ثلاث مائة وثمانية فيبقى تاريخ دوقلطيانوس', None, None, 'جعلنا تاريخ اغسطس', 'This sentence so in the copy of 1082. The print has it in brackets, with حصّلنا.'),
 (493, '٣١٧٨', '٣١٧٩', None, None, '٣١٧٩', 'So the copy of 1082, and so P0494 and P0497. The print and the manuscript of 1108 have 3,178.'),
 (559, 'بعد موالاة سليمان', 'بعد موت سليمان', 'after their allegiance to Solomon', 'after the death of Solomon', 'بعد موت سليمان', 'So the copy of 1082. The print and the manuscript of 1108 have موالاة, “allegiance.”'),
 (565, 'فى شهر تلقيح الاشجار لانى اخرجتكم من مصر', 'فى شهر فقاح الاشجار لانى اخرجتكم من مصر فيه', 'in the month when the trees are pollinated, for I brought you out of Egypt', 'in the month when the trees blossom, for in it I brought you out of Egypt', 'فقاح الاشجار ... فيه', 'So the copy of 1082. The others have تلقيح, “pollination,” and not the word فيه, “in it.”'),
 (568, 'يحمل اسم شفط على شهر الكبس فيجعلهما', 'يحمل اسم شفط على شهرين فيجعلهما', 'some of them give the leap month the name Shevaṭ, so that they have', 'some of them give the name Shevaṭ to two months, so that they have', 'اسم شفط على شهرين', 'So the copy of 1082. The others have على شهر الكبس, “to the leap month.”'),
 (576, 'لان التى يتلوها يوم اثنين', 'لان اول التى تتلوها يوم اثنين', None, None, 'لان اول التى تتلوها', 'So the copy of 1082. The others have lost the word اول, “the beginning.”'),
 (583, 'لا يتأتى لتمييزها ولايتأتى فى تحصيلها', 'لا يتأنى لتمييزها ولا يتأنى فى تحصيلها', None, None, 'لا يتأنى', 'So the copy of 1082, “does not take his time.” The others have يتأتى.'),
 (588, 'ونقرر ( ج ز )', 'ونفرز ( ج ز )', 'Set [GZ] equal to [DE]', 'Mark off [GZ] equal to [DE]', 'ونفرز', 'So the copy of 1082. The others have ونقرر, “we establish.”'),
 (622, 'زال اتصاله بالصوم الحال', 'زال اتصاله بالصوم الخالى', 'then it is no longer tied to the current one', 'then it is no longer tied to the one that is past', 'بالصوم الخالى', 'So the copy of 1082, with the dot. The others have الحال, “the present one.”'),
 (767, 'ج، نه، لد، يح، لز', 'ج، نه، لد، لح، لز', None, None, 'لد، لح، لز', 'So the copy of 1082, and so by calculation. The others have يح, 18, for لح, 38.'),
 (829, 'ونخرج : د ر ،', 'ونخرج : د ز ،', 'Draw [DR] parallel', 'Draw [DZ] parallel', '[DZ] ... [AZ] ... [ZS]', 'So the copy of 1082, with the dot of ز here, in the two next places, and in its drawing. The others have ر.'), (829, 'مقدار قوس : ا ر ،', 'مقدار قوس : ا ز ،', 'the arc [AR]', 'the arc [AZ]', '', ''), (829, 'بالحساب و : ر س ،', 'بالحساب و : ز س ،', '[RS]', '[ZS]', '', ''),
 (830, 'ستة وثلثين ومنهم', 'ستة وثلثى ومنهم', None, None, 'ستة وثلثى', 'So the copy of 1082, 6 2/3. The others have وثلثين, “thirty-six.”'),
 (1021, 'وهاهنا قسم انما لا نذكره', 'وهاهنا قسم آخر لا نذكره', 'There is one more case, which we leave out of the list only because it', 'There is another case, which we leave out of the list because it', 'قسم آخر', 'So the copy of 1082. The others have انما, “only.”'),
 (1115, 'فى الصورة الباقية التى', 'فى الصور الباقية التى', 'north in the remaining case, where', 'north in the remaining figures, where', 'فى الصور الباقية', 'So the copy of 1082. The others have the singular.'),
 (1168, 'لكنه مقدار : م ز ،', 'لكنه مقدار : م س ،', None, None, 'مقدار [MS]', 'So the copy of 1082, though its letters are not clear. The others have [MZ]. Read بمقدار.'),
 (1201, 'فى تحويل الوقت والطالع من أفق آخر', 'فى تحويل الوقت والطالع من أفق الى آخر', 'Transferring the time and the ascendant from another horizon', 'Transferring the time and the ascendant from one horizon to another', 'من أفق الى آخر', 'So the copy of 1082. The others have من أفق آخر, “from another horizon.”'),
 (1206, 'و : د ل م ، من معدل النهار', 'و : د ا م ، من معدل النهار', 'Let [DLM] be part of the equator', 'Let [DAM] be part of the equator', '[DAM]', 'So the copy of 1082; [A] is needed below for the arc [AM]. The others have [DLM].'),
 (1231, 'مقام أحد قد واطأه', 'مقام أحد بها قد واطأه', 'in place of someone with whom he had arranged to observe', 'in place of someone there with whom he had arranged to observe', 'احد بها', 'So the copy of 1082. The others do not have بها, “there.”'),
 (1234, 'التى نقّررها', 'التى نفرزها', None, None, 'نفرزها', 'So the copy of 1082, “that we mark off.” The others have نقررها.'), (1244, 'ونقرر منها قوس', 'ونفرز منها قوس', None, None, 'ونفرز', 'So the copy of 1082, “we mark off.” The others have ونقرر.'),
 (1455, 'وأجزاء المسافة : يه ، ب ، د ،', 'وأجزاء المسافة : يه ، ب ، ز ،', None, None, '', ''), (1456, 'صد ، يط ، يز', 'صد ، يط ، يد', None, None, '⟨94;19,14⟩', 'So the copy of 1082, and so half the sum. The print has 17 in the last place.'),
 (1481, 'بها فلك الاوج تحقيقا', 'بها فلك الاوج تخفيفا', 'the circle of the awj, the apogee, in the strict sense', 'the circle of the awj, the apogee, for short', 'فلك الاوج تخفيفا', 'So the copy of 1082, with the dots. The others have تحقيقا, “in the strict sense.”'),
 (1494, 'فيكون فى هذا المثال على: ب', 'فيكون فى هذا الممثل على: ب', 'so in this example it is at [B]', 'so it is at [B] on this circle', 'فى هذا الممثل', 'So the copy of 1082, “on this parecliptic.” The others have المثال, “example.”'),
 (1504, 'وناهيك بقصور اوقاتها دائما على الافق', 'وناهيك بدور اوقاتها دائما على الافق', 'the times are always restricted to the horizon and the meridian', 'the times always come round to the horizon and the meridian', 'بدور اوقاتها', 'So the copy of 1082. The others have بقصور.'),
 (1512, 'على اجزاء الساعة المذكورة', 'على آخر الساعة المذكورة', 'If we add that to the parts of the hour just mentioned', 'If we add that to the end of the hour just mentioned', 'على آخر الساعة', 'So the copy of 1082, and so he has reckoned in P1511. The others have اجزاء, “the parts.”'),
 (1520, '٠ ، ب ، كح ، لح ، لج ، ما بين', '٠ ، ب ، كح ، لح ، نج ، ما بين', '⟨0;2,28,38,33⟩', '⟨0;2,28,38,53⟩', '⟨0;2,28,38,53⟩', 'So the copy of 1082, and so by calculation. The others have 33 in the last place.'),
 (1529, 'فصول الستة', 'فصول السنة', None, None, 'فصول السنة', 'So the copy of 1082. The others have الستة, “the six.”'), (1532, 'من غير خبر أو الغاء', 'من غير جبر أو الغاء', None, None, 'من غير جبر', 'So the copy of 1082, “without completing.” The others have خبر.'),
 (1542, 'فى فلك اوجها عندى متساوية لعودتها', 'فى فلك اوجها عندى مساوية لعودتها', None, None, 'مساوية لعودتها', 'So the copy of 1082. The others have متساوية.'),
 (1584, 'خارج مركزه على : ط ، مركز العالم', 'خارج مركز : ه ، على : ط ، مركز العالم', 'Let the circle of the apogee [ABG] be eccentric with respect to [T], the center of the world', 'Let the circle of the apogee [ABG], with center [E], be eccentric with respect to [T], the center of the world', 'مركز [E]', 'So the copy of 1082, with the stroke that marks a letter of the figure. The others have مركزه, “its center.”'),
 (1604, 'تغير النقطة المحاذية التى صيرت بالاصطلاح', 'تغير النقط المحاذية للتى صيرت بالاصطلاح', 'As long as the point in alignment, which we made the starting point by convention, keeps changing', 'As long as the points aligned with the one that was made the starting point by convention keep changing', 'النقط المحاذية للتى', 'So the copy of 1082. The others have النقطة المحاذية التى, “the aligned point that.”'),
 (1604, 'وتعرىّ عن اختلاف التعديل', 'وتعرى عن الاختلاف والتعديل', 'It is free of variation in the equation', 'It is free of inequality and of equation', 'عن الاختلاف والتعديل', 'So the copy of 1082. The others have عن اختلاف التعديل.'),
 (1610, 'مما بين المركزين وهو : ه ز ، فى الرابع', 'مما بين المركزين وهو هو فى الرابع', 'smaller than the distance between the centers, which in the fourth position is [EZ]', 'smaller than the distance between the centers, and in the fourth position it is that distance itself', 'وهو هو فى الرابع', 'So the copy of 1082. The others have [EZ].'),
 (565, 'من مبدأ غير دائم', 'من مبدائه غير دائم', None, None, 'من مبدائه', 'So the copy of 1082, “from its start.” The others have مبدأ.'), (698, 'نصف القطر لنسبة الخمسة', 'نصف القطر نسبة الخمسة', None, None, 'نسبة الخمسة', 'So the copy of 1082. The others have لنسبة.'), (1056, 'بعد الزيادة و النقصان', 'بعد الزيادة او النقصان', None, None, 'الزيادة او النقصان', 'So the copy of 1082, “or.” The others have و, “and.”'),
 (1196, 'فان كان الزمان الدائر للماضى', 'فان كان ازمان الدائر للماضى', None, None, 'ازمان الدائر', 'So the copy of 1082, “the times of the elapsed arc.” The others have الزمان الدائر.'), (1225, 'فى هذه المقالة أمثالها', 'فى هذه المقالة من أمثالها', None, None, 'من أمثالها', 'So the copy of 1082. The others do not have من.'), (1429, 'معلوم منه ومن : ك ه ،', 'معلوم ومنه ومن : ك ه ،', None, None, 'معلوم ومنه', 'So the copy of 1082. The others do not have the first و, “and.”'),
 (1477, 'وروز خرداذ: ز، من', 'وروز خرداذ: و، من', None, None, 'روز خرداذ و', 'The numeral 6 so in the copy of 1082. The print and the manuscript of 1108 (f. 93r) have 7. Khurdādh is the name of the 6th day of the Persian month, and by the other dates the day is the 6th.'), (1511, 'يا، كا، ب، يز، لب', 'يا، كا، ب، نز، لب', None, None, '⟨351;2,57,32⟩', '57 so in the copy of 1082, and so by calculation. The others have 17.'),
 (1517, 'وزدنا على القدر على المتقدم', 'وزدنا القدر على المتقدم', None, None, 'وزدنا القدر على المتقدم', 'So the copy of 1082. The others have على twice.'), (1534, 'والخريف ، قط ،', 'والخريف ، فط ،', None, None, '', ''), (1538, 'والاوتار التى تفاوت فيهما', 'والاوتار الى تفاوت فيهما', None, None, 'الى تفاوت فيهما', 'So the copy of 1082; الى belongs to يؤدى, “leads to.” The others have التى.'),
 (1560, 'فى التناقص اذ فارقه', 'فى التناقص اذا فارقه', None, None, 'اذا فارقه', 'So the copy of 1082. The others have اذ.'), (1565, 'بينهما فقطيع ممن', 'بينهما ففظيع ممن', None, None, 'ففظيع', 'So the copy of 1082, “it is monstrous.” The others have فقطيع.'), (1565, 'من الاسد فيما بينهما يكون', 'من الاسد فبقياس ما بينهما يكون', None, None, 'فبقياس ما بينهما', 'So the copy of 1082, “by the measure of what lies between them.” The others have فيما بينهما.'),
]
EDITORS = [      # what the editors of the print put into the text: taken out, with an entry in the list of readings
 (2585, '(ب ٢١٨ الف، ج ٣٦٧ ب، م ٢٤١ الف، ل ٢٤٠ الف) المقالة', 'المقالة', None, None, 'المقالة الحادية عشرة', 'Before the title the print has the leaf numbers of four manuscripts, (ب ٢١٨ الف، ج ٣٦٧ ب، م ٢٤١ الف، ل ٢٤٠ الف), an addition of its editors.'),
 (1701, 'فهو قبل العقدة (١) وليكن', 'فهو قبل العقدة وليكن', None, None, '', ''),      # the number of a footnote
]
VARIANTS = [      # what the copy of 1082 has and we did not take into the text: passage, our words, note
 (305, 'مجوس السغد', 'The copy of 1082 has فرس السغد, “the Persians of Sogdiana.”'), (308, 'بما اريد من الاجزاء', 'The copy of 1082 has بما هو ازيد, “into even more parts than that.”'), (348, 'السنة السميّة', 'The copy of 1082 has السنة القمرية, “the lunar year.”'), (417, 'ثلاث مائة وستة وستون', 'The copy of 1082 has 365.'),
 (420, 'معرفة تاريخهما', 'The copy of 1082 has معرفة تاريخى القبط وفيلفس, “finding the dates of the Copts and of Philip.”'), (441, 'وآبان ماه', 'The copy of 1082 does not have these words, “and Ābān-month.”'), (445, 'واسمائهم', 'The copy of 1082 does not have “and their names.”'), (493, 'التواريخ الحديثة', 'The copy of 1082 does not have الحديثة, “recent.”'),
 (545, 'عن سوءتها', 'The copy of 1082 has سرتها, “her navel.”'), (546, 'والخبر مستفيض', 'The copy of 1082 does not have these words, “it is widely reported.”'), (552, 'فهما ناداب بكره وابيهوا', 'The copy of 1082 has فهما فتيان, “they were two youths,” without the names.'), (568, 'وانتقالها مع الثانى', 'The copy of 1082 has واتصالها, “stayed joined to.”'), (571, 'من الحجّ', 'The copy of 1082 does not have the pilgrimage.'),
 (588, 'من السنين القمرية', 'The copy of 1082 has السنين اليهودية, “Jewish years.”'), (602, 'فى هذا الجدول', 'The copy of 1082 adds الذى فى ظهر الورقة, “which is on the back of the leaf.”'), (623, 'على وجه الافاضة', 'The copy of 1082 has على وجه الارض بالافاضة, “on the face of the earth, by emanation.”'), (647, 'يضعون فيها', 'The copy of 1082 has يصنعون, “they prepare.”'),
 (769, 'وان كانت صما', 'The copy of 1082 does not have these words, “even if it is irrational.”'), (932, 'ابى الحسين بن الصوفى', 'The copy of 1082 has الصوفى here and بن الصوفى in P1451. It is the same man.'), (1018, 'يوافى فلك نصف النهار', 'The copy of 1082 has يرى فى, “is seen on.”'), (1036, 'ثم ينفصل عنها', 'The copy of 1082 has لم تنفصل عنها, “they do not differ from it.”'),
 (1154, '[LHN]', 'The copy of 1082 has [LHZ], in its drawing too.'), (1454, 'سبعة واربعون', 'The copy of 1082 has 49. Its scribe has 9 for 7 in other places too.'), (1472, 'مب، يج', 'The copy of 1082 has 23 minutes. The two observations give 42;0 to 42;1.'), (1481, 'اشتهرت هذه اللفظة', 'The copy of 1082 has استمرت, “has stayed in use.”'),
 (1517, 'ابى الحسين السامرى', 'The copy of 1082 has ابى الحسن.'), (1530, 'المرفوضة', 'The copy of 1082 has الموصوفة, “those described.”'), (1532, '٠، ب، ح، يط، كز', 'The copy of 1082 has نط, 59, for يط, 19.'), (1535, 'فج ، د ، لح', 'The copy of 1082 has يح, 18, for لح, 38.'), (1536, 'صج ، نو ، م', 'The copy of 1082 has نز, 57, for نو, 56.'),
 (1542, 'الاوسط وادوارها المتساوية', 'The copy of 1082 has من ادوارها, “from its equal revolutions.”'), (1544, '[TA]', 'The copy of 1082 has [TZ]. A line parallel to [TA] is the line of the apogee itself; [TG] may be meant.'), (1601, 'جدّا', 'The copy of 1082 does not have this word, “serious.”'),
]
DROP = [(1025, 'celestial bodies'), (1051, 'parabolas and ellipses'), (2330, 'diametrically opposite'), (2307, 'counted at the center'), (2308, 'Angle [AZB] measures the first motion')]      # notes that say nothing; two slips of ours: he counts an angle at the circumference in two ways, and the text is right
NOTE = [      # passage, words in a note, words now
 (813, 'The name Al-Bīrūnī', 'The name al-Bīrūnī'), (1192, 'crooked hours', 'seasonal hours'), (2308, ' The central angle gives the full sum.', ''), (1857, 'Longitude update with the intended operation', 'The sun’s place at the event, with the multiplication that is meant'),
 (2625, 'd_{\\rm end}=\\theta+\\tfrac12m', 'd_{\\rm end}=\\theta+m'), (2786, 'not the physical body of a planet.', 'not the physical body of a planet. It is the word translated as “body” in P2625 and P2626.'), ]
LION = 'The bright star on the heart of the Lion, Regulus (α Leonis).'
def visible(t):
    a = re.search(r'manuscript of 1108 \(f\. \d+[rv]\) (?:also )?(?:has|seems to have) the same|manuscript of 1108 \(f\. \d+[rv]\) too|manuscript of 1108 \(f\. \d+[rv]\) (?:also )?has [^.]{1,60} too', t); b = re.search(r'The cop(?:y|ies) of 1167(?: and 1082)? ha(?:s|ve) the same(?: words| number)?\.', t)
    t = re.sub(r' ?The manuscript of 1108 \(f\. \d+[rv]\) (?:also )?(?:has|seems to have) the same (?:slip|words?|letters?|numbers?|text|rule as the print|order|wording)(?: as the print)?\.', '', t); t = re.sub(r' ?The cop(?:y|ies) of 1167(?: and 1082)? ha(?:s|ve) the same\.', '', t)
    t = re.sub(r'The manuscript of 1108 \(f\. \d+[rv]\) has the same number, but it ', 'The number ', t)
    t = re.sub(r' ?The manuscript of 1108 \(f\. \d+[rv]\) (?:also )?(?:has|says) [^.]{0,60}?(?:, and the next ones are calculated from it)?, so (?:this|it|the slip|the reasoning) is ([^.]*)\.', lambda m: ' The slip is ' + {'an old slip or al-Bīrūnī’s own': 'old, or al-Bīrūnī’s own', 'al-Bīrūnī’s own': 'al-Bīrūnī’s own'}.get(m[1], m[1]) + ('; he calculates on with the number.' if 'calculated from it' in m[0] else '.'), t)
    t = re.sub(r' ?The manuscript of 1108 \(f\. \d+[rv]\) (?:also )?has (?:\S+|42 1/2|the same slip)(?: too)?\.', '', t) if b else t; t = t.strip(); return (t + (' All copies have it so.' if a and b and 'All copies' not in t else '')).strip()
def apply(T, N, bad, AR):
    c = [0, 0, 0, 0, 0]; P = lambda n: 'P%04d' % n
    def change(n, a, b, what):
        if T[n].count(a) < 1 or (T[n].count(a) > 1 and not (n in (1258, 1722, 1701))): bad.append((what, n, a[:70], 'found %d times' % T[n].count(a))); return False
        T[n] = T[n].replace(a, b, 1); 
        for m in N:
            if m[0] == P(n) and a in m[3]: m[3] = m[3].replace(a, b)
        return True
    for x in MEND:
        n, a, b, w = x[:4]; h = x[4] if len(x) > 4 else b
        if change(n, a, b, 'mend'): N.append([P(n), 'note', '', h, w.replace('faniyan', 'fāniyan').replace('baqiyan', 'bāqiyan')]); c[0] += 1
        if h not in T[n]: bad.append(('mend: words of the note', n, h))
    for n, k, w in KEEP:
        L = [m for m in N if m[0] == P(n) and m[1] == 'slip' and (k in m[4] or k in m[3])]
        if not L: bad.append(('keep', n, k)); continue
        m = L[0]; N.append([m[0], 'note', m[2], m[3], w or visible(m[4])]); c[1] += 1
    for n, k in copy_1167.AWAY:
        L = [m for m in N if m[0] == P(n) and k in ' | '.join(m[2:])]
        if not L: bad.append(('away', n, k))
        for m in L: N.remove(m)
    for n, a, b, e, f, h, w in EDITORS + ARABIC + copy_1167.ARABIC:
        v = AR[n] if isinstance(AR[n], str) else None
        if v is None or v.count(a) != 1: bad.append(('arabic', n, a)); continue
        AR[n] = v.replace(a, b)
        if e: change(n, e, f, 'arabic')
        if n in (335, 493, 1455): [N.remove(m) for m in list(N) if m[0] == P(n) and m[1] == 'slip' and (('الى يوم آخر' in m[2]) if n == 335 else ('٣١٧' in m[2]) if n == 493 else False)]
        if w: N.append([P(n), 'slip', h, f or '', w])
    for n, h, w in VARIANTS + copy_1167.VARIANTS: N.append([P(n), 'slip', h, '', w]); bad.extend([('variant', n, h)] if '[' not in h and '⟨' not in h and isinstance(AR[n], str) and h not in AR[n] else [])
    for n, a, b in PLAIN: c[2] += change(n, a, b, 'plain')
    for n, h, w in OWN:
        if h not in T[n]: bad.append(('own', n, h))
        N.append([P(n), 'note', '', h, w]); c[3] += 1
    for n, h in DROP:
        L = [m for m in N if m[0] == P(n) and h in m[3]]
        if not L: bad.append(('drop', n, h))
        for m in L: N.remove(m); c[4] += 1
    for n, a, b in NOTE + copy_1167.NOTE:
        L = [m for m in N if m[0] == P(n) and (a in m[4] or a in m[3])]
        if not L: bad.append(('note', n, a))
        for m in L: m[4] = m[4].replace(a, b); m[3] = m[3].replace(a, b)
    seen = set()
    for m in list(N):
        if m[1] == 'slip': continue
        if m[3].lower().strip() in ('the lion’s heart', "the lion's heart"): m[4] = LION
        m[4] = re.sub(r'\b(time|day) triangle', lambda x: 'triangle of the ' + x[1], m[4]); m[4] = re.sub(r'(?<![.“] )(?<!^)\b(Sun|Moon|Earth)(’s|s)?\b', lambda x: x[0][0].lower() + x[0][1:], m[4]); m[4] = re.sub(r'\b[Tt]he (last |first |second )?(word|number|verb|letter)(s?) so in\b', lambda x: 'The %s%s%s stand%s so in' % (x[1] or '', x[2], x[3], '' if x[3] else 's'), m[4])
        k = (m[0], m[3], m[1])
        if m[1] == 'term' and k in seen: N.remove(m); c[4] += 1
        seen.add(k)
    BOOKS = r'(?<![*\w])(Almagest|Elements|Planetary Hypotheses|Introduction to Spherics|Geography|Phenomena|The Traces That Remain of the Ages That Are Gone|Khaṇḍakhādyaka|Ghurrat al-Zījāt|Zīj al-Shāh|Zīj al-Mustakhraj|Zīj-i Shahrīyārān|Compendium)(?![*\w])'      # titles of books in italics everywhere
    for n in T: T[n] = re.sub(BOOKS, r'*\1*', T[n])
    for m in N:
        if m[1] != 'slip': m[4] = re.sub(BOOKS, r'*\1*', m[4])
    for n in T: T[n] = re.sub(r"(?<=\w)'(?=\w)|(?<=\w)'(?=\s)", '’', T[n])
    return 'mended %d, remarks made visible %d, plain %d, own notes %d, taken out %d' % tuple(c)
