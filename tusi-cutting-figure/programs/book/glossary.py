# -*- coding: utf-8 -*-
"""The glossary of the book as the reader sees it: the words of al-Tusi with their English, and what the old books say about some of them.
TERMS: group (English, Arabic), rows (Arabic, transliteration, English, remark, words to look for in the text: their first place gives the page).
QUOTES: (English word, transliteration, Arabic word, [(English of the quotation, its source in English, the quotation, its source in Arabic)]).
The quotations are those of tr/terms.py, which the translator had beside the text.      Claude Opus 5.6 at effort max, 28 December 2026"""
TERMS = [
 (('The book', 'الكتاب وأجزاؤه'), [
  ('الشكل القطاع', 'al-shakl al-qaṭṭāʿ', 'the cutting figure', 'Four straight lines, or four arcs of great circles, of which every two cut each other. Today: the complete quadrilateral. The word stands without vowel signs in the text; only in the heading of Book Two the print of 1891 gives them, *quṭāʿ*. Today it is mostly read *qaṭṭāʿ*, that which cuts.', 'بالقطاع'),
  ('القطاع السطحى؛ القطاع الكرى', 'al-qaṭṭāʿ al-saṭḥī; al-qaṭṭāʿ al-kurī', 'the plane cutting figure; the spherical cutting figure', '', 'القطاع السطحى'),
  ('مقالة؛ فصل؛ شكل', 'maqāla; faṣl; shakl', 'book; chapter; proposition', 'With a number, *shakl* is a proposition; otherwise it is a figure.', 'مقالات'),
  ('قاعدة؛ تذكرة؛ مقدمة؛ خاتمة', 'qāʿida; tadhkira; muqaddima; khātima', 'foundation; reminder; lemma; conclusion', '', 'قاعدة'),
  ('صورة؛ نوع', 'ṣūra; nawʿ', 'form; kind', '*Ṣūra* is also the drawing.', 'عشرة صورة'),
  ('دعوى؛ اصل؛ فرع؛ لواحق', 'daʿwā; aṣl; farʿ; lawāḥiq', 'claim; root; branch; what follows from it', 'We would call a branch a corollary.', 'دعاوى'),
  ('ضرب', 'ḍarb', 'mood; case', 'A sort, a case. “Mood” is the old English word for the varieties of a figure of the syllogism, with which he compares them; it has nothing to do with feelings. Where the comparison is absent the book says “case.” With numbers *ḍarb* is multiplication.', 'هذه الدعاوى ضروب'),
  ('برهانه؛ اقول؛ وذلك ما اردناه', 'burhānuh; aqūl; wa-dhālika mā aradnāh', 'proof; I say that; and that is what we wanted', '', 'وذلك ما اردناه'),
  ('هذا خلف', 'hādhā khalf', 'which is absurd', 'It says that what has come out contradicts what was assumed.', 'هذا خلف'),
  ('مؤامرة', 'muʾāmara', 'procedure', 'The steps of a calculation, without the proof.', 'مؤامرة'),
  ('قانون', 'qānūn', 'rule', '', 'قوانين'),
  ('اهل هذا العلم؛ اهل الصناعة؛ القدماء؛ المتأخرون', 'ahl hādhā l-ʿilm; ahl al-ṣināʿa; al-qudamāʾ; al-mutaʾakhkhirūn', 'the people of this science; the people of the craft; the ancients; the moderns', '', 'اهل هذا العلم'),
  ('المنجمون', 'al-munajjimūn', 'the astronomers', '', 'المنجمين')]),
 (('Ratios', 'النسب'), [
  ('نسبة [A] الى [B] كنسبة [G] الى [D]', 'nisbat A ilā B ka-nisbat G ilā D', 'the ratio of [A] to [B] is the ratio of [G] to [D]', '', None),
  ('النسبة المؤلفة؛ النسبة البسيطة', 'al-nisba al-muʾallafa; al-nisba al-basīṭa', 'the compound ratio; a simple ratio', 'The size of the compound ratio is the product of the sizes of the others.', 'النسب المؤلفة'),
  ('تجزية', 'tajziya', 'splitting', 'The opposite of compounding: one ratio is divided by another.', 'تجزي'),
  ('مقدم؛ تالى', 'muqaddam; tālī', 'antecedent; consequent', '', 'نسبة مقدم'),
  ('حد', 'ḥadd', 'term; end', 'The term of a ratio, the end of a line or an arc.', 'حدى'),
  ('مقدار النسبة', 'miqdār al-nisba', 'the size of the ratio', 'The number that gives it, the second term divided by the first: the size of the ratio of 2 to 6 is 3, the reverse of today’s value.', 'والعدد السمى'),
  ('الواحد', 'al-wāḥid', 'the unit; one', '', 'الواحد'),
  ('لوح؛ حيز', 'lawḥ; ḥayyiz', 'tablet; group', 'The six magnitudes of a compound ratio stand on a tablet and make two groups of three. The three of one group multiplied together are as much as the three of the other.', 'لوح'),
  ('مسطح؛ مجسم', 'musaṭṭaḥ; mujassam', 'rectangle; solid', 'The product of two magnitudes, and of three.', 'مسطح'),
  ('مثناة، مثلثة، مربعة بالتكرير', 'muthannāt, muthallatha, murabbaʿa bi-l-takrīr', 'taken twice, three times, four times', 'The ratio is compounded with itself: “taken twice” is today the square of the ratio and not its double.', 'بالتكرير'),
  ('بالمساواة المنتظمة؛ بالمساواة المضطربة', 'bi-l-musāwāt al-muntaẓima; bi-l-musāwāt al-muḍṭariba', 'by equality in order; by disturbed equality', 'Euclid, Elements V.22 and V.23.', 'بالمساواة المنتظمة'),
  ('بالخلاف؛ بالابدال؛ عكس؛ قلب', 'bi-l-khilāf; bi-l-ibdāl; ʿaks; qalb', 'inversely; alternately; converse; conversion', '', 'بالخلاف'),
  ('بالتكافى', 'bi-l-takāfī', 'reciprocally', '', 'التكافى'),
  ('تركيب؛ تفصيل', 'tarkīb; tafṣīl', 'composition; separation', 'The two claims that Ptolemy proves. In the first, one term of the compound ratio lies upon the other; in the second they lie side by side. This “composition” is not the compounding of ratios: the ratio is a compound one in both claims.', 'ونسبة التركيب'),
  ('لوازم؛ متلازمة', 'lawāzim; mutalāzima', 'what it brings with it; that go together', '', 'لوازم'),
  ('مرتبة؛ مشوشة؛ منعكسة', 'murattaba; mushawwasha; munʿakisa', 'in order; jumbled; reversed', 'Of the ratios in a claim.', 'مشوشة')]),
 (('The figure', 'الشكل'), [
  ('خط', 'khaṭṭ', 'line', 'Also where we would say segment.', None),
  ('ركن', 'rukn', 'pillar', 'Each of the four long lines that hold the figure up. Three points and three segments lie on each.', 'باركان الشكل'),
  ('الركن المعطل؛ المثلث المعطل', 'al-rukn al-muʿaṭṭal; al-muthallath al-muʿaṭṭal', 'the idle pillar; the idle triangle', 'The pillar and the triangle whose lines take no part in the compound ratio.', 'الركن المعطل'),
  ('مشاركة؛ مباينة', 'mushāraka; mubāyana', 'partnership; having nothing to do with each other', 'Two of the twelve lines are partners when they lie on one pillar, enclose an angle of a triangle, or lie between the same two pillars. Only partners stand together in a ratio. The Arabic words are a pair, to share and to part: every line has five partners and is parted from the other six.', 'المشاركة'),
  ('متسامت', 'mutasāmit', 'in one straight line', '', 'متسامتة'),
  ('الزاوية المشتركة؛ زاوية المقدم؛ زاوية التالى', 'al-zāwiya al-mushtaraka; zāwiyat al-muqaddam; zāwiyat al-tālī', 'the shared angle; the angle of the antecedent; the angle of the consequent', '', 'الزاوية المشتركة'),
  ('الموازى؛ المتمم', 'al-muwāzī; al-mutammim', 'the parallel; the completing line', 'What he draws for the proofs of Book Two. With the completing line one ratio is made into two.', 'الخط الموازى'),
  ('الفصل المشترك', 'al-faṣl al-mushtarak', 'the line they have in common', 'Of two planes.', 'الفصل المشترك'),
  ('موقع العمود', 'mawqiʿ al-ʿamūd', 'the foot of the perpendicular', '', 'موقع'),
  ('جهة', 'jiha', 'side, direction', '', 'جهات'),
  ('على استقامة', 'ʿalā istiqāma', 'straight on', '', 'استقامة')]),
 (('Arcs, sines, and shadows', 'القسي والجيوب والأظلال'), [
  ('قوس؛ وتر', 'qaws; watar', 'arc; chord', '', 'قسى الدوائر'),
  ('وتر الزاوية؛ وتر القائمة', 'watar al-zāwiya; watar al-qāʾima', 'the side that subtends the angle; the side that subtends the right angle', 'The side opposite the angle. It is called a chord because it is one in the circle around the triangle. The second is the hypotenuse.', 'وتر تلك الزاوية'),
  ('جيب', 'jayb', 'sine', 'Half the chord of twice the arc: a line, not a number.', 'جيب'),
  ('الجيب الاعظم؛ الجيب كله', 'al-jayb al-aʿẓam; al-jayb kulluh', 'the greatest sine; the whole sine', 'The sine of a quarter circle, that is, the radius.', 'الجيب الاعظم'),
  ('جيب التمام', 'jayb al-tamām', 'the sine of the complement', 'Today the cosine.', 'جيب تمام'),
  ('تمام؛ تمام من نصف الدور', 'tamām; tamām min niṣf al-dawr', 'complement; complement to the half circle', 'The second is today the supplement. The Arabic has one word for both.', 'لتمام الاخرى'),
  ('ظل', 'ẓill', 'shadow', 'Today the tangent.', 'ظل القوس'),
  ('قطر الظل', 'quṭr al-ẓill', 'the hypotenuse of the shadow', '*Quṭr* is a diameter and a diagonal, here the slanting line across the triangle of the gnomon and its shadow. Today the secant.', 'قطر الظل'),
  ('الظل الاول، المعكوس؛ الظل الثانى، المستوى', 'al-ẓill al-awwal, al-maʿkūs; al-ẓill al-thānī, al-mustawī', 'the first, reversed shadow; the second, level shadow', 'Today tangent and cotangent. In Europe they were called *umbra versa* and *umbra recta*.', 'الظل الاول'),
  ('اصابع؛ اقدام', 'aṣābiʿ; aqdām', 'fingers; feet', 'Parts in which the astronomers measure the second shadow.', 'اصابع'),
  ('الشكل المغنى', 'al-shakl al-mughnī', 'the figure that suffices', 'The sine theorem. It makes the cutting figure, and with it the compound ratio, unnecessary.', 'بالشكل المغنى'),
  ('الشكل الظلى', 'al-shakl al-ẓillī', 'the shadow figure', 'The rule of tangents.', 'بالشكل الظلى'),
  ('نقوّسه فى جدول الجيب', 'nuqawwisuh fī jadwal al-jayb', 'look up its arc in the table of sines', '', 'فى جدول الجيب'),
  ('المحفوظ', 'al-maḥfūẓ', 'the number kept', 'It is set aside for a later step.', 'المحفوظ'),
  ('ميل؛ ميل ثانى؛ عرض', 'mayl; mayl thānī; ʿarḍ', 'declination; second declination; latitude', 'The words hold here for any two great circles: they say how far a point of the one has moved away from the other. *Mayl* is a leaning, *ʿarḍ* a breadth. No equator and no place on the Earth is meant.', 'ميل'),
  ('الدور؛ ثمن الدور', 'al-dawr; thumn al-dawr', 'the full circle; an eighth of the circle', '', 'الدور'),
  ('جزء؛ دقيقة', 'juzʾ; daqīqa', 'part; minute', 'The circle has 360 parts, the diameter 120.', 'مائة وعشرين')]),
 (('The sphere', 'الكرة'), [
  ('الدوائر العظام؛ القسى العظام', 'al-dawāʾir al-ʿiẓām; al-qisī al-ʿiẓām', 'great circles; arcs of great circles', '', 'العظام'),
  ('قطب؛ منطقة؛ مدار', 'quṭb; minṭaqa; madār', 'pole; belt; parallel circle', 'The belt of a pole is the great circle halfway between it and the opposite pole.', 'قطب'),
  ('ربع', 'rubʿ', 'quarter', 'Of a great circle.', 'من الربع'),
  ('سطح الكرة؛ بسيط الكرة', 'saṭḥ al-kura; basīṭ al-kura', 'the surface of the sphere', '', 'سطح الكرة'),
  ('ببعد ضلع المربع', 'bi-buʿd ḍilʿ al-murabbaʿ', 'at the distance of the side of the square', 'The side of the square in a great circle is the chord of a quarter. It is the opening of the compasses with which one draws a great circle around its pole. *Murabbaʿ* is any figure with four sides; here the square is meant.', 'ضلع المربع'),
  ('حادة؛ قائمة؛ منفرجة', 'ḥādda; qāʾima; munfarija', 'acute; right; obtuse', '', 'منفرجة'),
  ('نصف قطر الكرة', 'niṣf quṭr al-kura', 'the radius of the sphere', '', 'انصاف اقطار الكرة')]),
 (('Books he names', 'الكتب المذكورة'), [
  ('كتاب الاصول', 'Kitāb al-uṣūl', 'Elements', 'Euclid', 'كتاب الاصول'),
  ('كتاب الاكر', 'Kitāb al-ukar', 'Spherics', 'Theodosius', 'الاكر'),
  ('كتاب مانالاوس فى الكرات', 'Kitāb Mānālāwus fī l-kurāt', 'Menelaus’s book on spheres', '', 'مانالاوس'),
  ('المجسطى', 'al-Majisṭī', 'Almagest', 'Ptolemy', 'المجسطى'),
  ('المجسطى الشاهى', 'al-Majisṭī al-shāhī', 'Royal Almagest', 'Abū Naṣr ibn ʿIrāq', 'بالمجسطى الشاهى'),
  ('مقاليد علم هيأة ما يحدث فى بسيط الكرة وغيره', 'Maqālīd ʿilm hayʾat mā yaḥduth fī basīṭ al-kura wa-ghayrihi', 'Keys to the Science of the Shapes That Arise on the Surface of the Sphere and Elsewhere', 'al-Bīrūnī', 'بمقاليد')]),
]
K, J, H, B, T = 'al-Khwārizmī the scribe, *Keys to the Sciences*, 10th century, p. %s', 'al-Jawharī, *al-Ṣiḥāḥ*, about 1000, %s', 'al-Khalīl, *Kitāb al-ʿAyn*, 8th century, %s', 'al-Bīrūnī, *al-Qānūn al-Masʿūdī*, 1030, p. %s', 'al-Tahānawī, *Kashshāf iṣṭilāḥāt al-funūn*, 18th century, %s'
QUOTES = [
 ('the cutting figure', 'al-qaṭṭāʿ', 'القَطّاع', [
  ('The cutting figure, with an *a* after the *q* and a doubled *ṭ*, is a piece of a circle whose tip lies either at its center or on its circumference.', K % 230, 'الشكل القطاع بفتح القاف وتشديد الطاء: قطعة من دائرة رأسها إما على مركزها وإما على محيطها', 'الخوارزمي الكاتب، مفاتيح العلوم، ص 230'),
  ('Take any four straight lines such that every pair intersects and no more than two intersect at any one point. The figure they make is the plane cutting figure.', 'al-Ṭūsī, p. 18', 'كل اربعة خطوط مستقيمة يتقاطع كل اثنين منهما ولا يتقاطع اكثر من اثنين على نقطة واحدة فالشكل الحادث منها هو القطاع السطحى', 'الطوسي، ص 18')]),
 ('My success comes from God alone', 'wa-mā tawfīqī illā bi-llāh', 'وما توفيقى الا بالله', [
  ('My success comes from God alone. In Him I put my trust, and to Him I turn.', 'Qurʾān 11:88', 'وَمَا تَوْفِيقِي إِلَّا بِاللَّهِ عَلَيْهِ تَوَكَّلْتُ وَإِلَيْهِ أُنِيبُ', 'القرآن 11:88'),
  ('To put one’s trust in another is to show that one cannot do it alone, and to rely on somebody else.', J % 'vol. 5, p. 1845', 'والتوكل: إظهار العجز والاعتماد على غيرك', 'الجوهري، الصحاح 5، 1845')]),
 ('who brings into being', 'mubdiʿ', 'مبدع', [
  ('*Ibdāʿ* is to make a work without a model and without following anybody ... Said of God Most High, it is to bring a thing into being without tool, matter, time, or place.', 'al-Rāghib al-Iṣfahānī, *al-Mufradāt*, 11th century, vol. 1, p. 110', 'الإبداع: إنشاء صنعة بلا احتذاء واقتداء ... وإذا استعمل في الله تعالى فهو إيجاد الشيء بغير آلة ولا مادة ولا زمان ولا مكان', 'الراغب الأصفهاني، المفردات 1، 110')]),
 ('That is the ordaining of the Almighty, the All-Knowing', 'dhālika taqdīr al-ʿazīz al-ʿalīm', 'ذلك تقدير العزيز العليم', [
  ('And the sun runs to its resting place. That is the ordaining of the Almighty, the All-Knowing.', 'Qurʾān 36:38', 'وَالشَّمْسُ تَجْرِي لِمُسْتَقَرٍّ لَهَا ذَٰلِكَ تَقْدِيرُ الْعَزِيزِ الْعَلِيمِ', 'القرآن 36:38')]),
 ('pillar', 'rukn', 'ركن', [
  ('A *rukn* is a strong side of a mountain or a house ... The *arkān* of a camel are the strength in its limbs; some say, its legs.', H % 'vol. 5, p. 354', 'والركن: ناحية قوية من جبل أو دار، والجمع: أركان ... وأركان الجمل: قواه في أعضائه، ويقال: قوائمه', 'الخليل، العين 5، 354'),
  ('This figure is made up of four lines, no two parallel or in one straight line ... We call them the pillars of the figure.', 'al-Ṭūsī, p. 28', 'هذا الشكل مؤلف من اربعة خطوط غير متوازية ولا متسامتة ... ونحن سميناها باركان الشكل', 'الطوسي، ص 28')]),
 ('idle', 'muʿaṭṭal', 'معطل', [
  ('*Taʿṭīl* is to stand empty, like a deserted house. A well is *muʿaṭṭala* when nobody comes to it for water and nobody draws from it. Whatever is left to go to waste is *muʿaṭṭal*.', H % 'vol. 2, p. 9', 'والتعطيل: الفراغ، ودار معطلة. وبئر معطلة، أي: لا تورد ولا يستقى منها. وكل شيء ترك ضائعا فهو معطل', 'الخليل، العين 2، 9'),
  ('Six of the twelve lines are its terms, and the other six are left idle.', 'al-Ṭūsī, p. 29', 'كانت ستة من الخطوط الاثنى عشر حدودها وبقيت الستة الباقية معطلة', 'الطوسي، ص 29')]),
 ('mood, figure, root, branch', 'ḍarb, shakl, aṣl, farʿ', 'ضرب، شكل، أصل، فرع', [
  ('This order is called the first of the figures of the syllogism.', K % 171, 'سمي هذا الترتيب: الشكل الأول من أشكال القياس', 'الخوارزمي الكاتب، مفاتيح العلوم، ص 171'),
  ('How like the figures of logic these claims are! The first figure is like the root, and the rest are like its branches.', 'al-Ṭūsī, p. 87', 'وما اشبه هذه الدعاوى باشكال المنطق فان الشكل الاول كالاصل وما عداه كالفروع له', 'الطوسي، ص 87')]),
 ('jumbled', 'mushawwash', 'مشوش', [
  ('*Washwasha* is talk that is all mixed up, and so is *tashwīsh*.', H % 'vol. 6, p. 299', 'والوشوشة: كلام في اختلاط، وكذلك التشويش', 'الخليل، العين 6، 299')]),
 ('the figure that suffices', 'al-mughnī', 'المغنى', [
  ('Chapter three: On what suffices in place of the cutting figure.', 'Abū Naṣr ibn ʿIrāq, *Royal Almagest*, in al-Ṭūsī, p. 125', 'الباب الثالث فيما يغنى عن الشكل القطاع', 'أبو نصر بن عراق، المجسطي الشاهي، عند الطوسي، ص 125'),
  ('It takes the place of the cutting figure in finding all the unknown arcs and dispenses with its different claims.', 'al-Ṭūsī, p. 107', 'يقوم فى معرفة جميع القسى المجهولة مقام الشكل القطاع ويغنى عن اختلاف دعاويها', 'الطوسي، ص 107')]),
 ('sine', 'jayb', 'الجيب', [
  ('The level sine is half the chord of twice the arc whose sine it is.', K % 228, 'الجيب المستوى هو نصف وتر ضعف القوس التي هو جيبها', 'الخوارزمي الكاتب، مفاتيح العلوم، ص 228'),
  ('Since the Indians use nothing but half chords, they gave the half the name of the whole, to make it easier to say.', B % 271, 'الهند اذا لم يستعملوا غير انصاف الاوتار اوقعوا اسم الكل على النصف تخفيفا فى اللفظ', 'البيروني، القانون المسعودي، ص 271')]),
 ('chord', 'watar', 'الوتر', [
  ('*Watar*, with a vowel on the *t*, is the string of a bow.', J % 'vol. 2, p. 842', 'والوتر بالتحريك: واحد أوتار القوس', 'الجوهري، الصحاح 2، 842'),
  ('Every side of a straight-sided triangle inscribed in a circle is the chord of an arc ... That is why they call the side the chord of that angle.', 'al-Ṭūsī, p. 51', 'كل ضلع من مثلث مستقيم الاضلاع تحيط به دائرة يكون وتر القوس ... ولذلك يعبرون عن ذلك الضلع بانها وتر تلك الزاوية', 'الطوسي، ص 51')]),
 ('shadow', 'ẓill', 'الظل', [
  ('It is called the first shadow because it begins as soon as the sun or a star rises, and also the reversed or upturned shadow because it lies the wrong way round, with its tip at the bottom.', T % 'vol. 2, p. 1150', 'ويسمى بالظل الأول لابتدائه في أول طلوع النير وبالظل المعكوس والمنكوس أيضا لكونه معكوسا في الوضع رأسه إلى تحت', 'التهانوي، الكشاف 2، 1150'),
  ('The hypotenuse of the shadow is for them the line of the ray from the tip of the gnomon to the tip of the shadow.', T % 'vol. 2, p. 1332', 'وقطر الظل عندهم هو الخط الشعاعي الواقع بين رأس المقياس ورأس الظل', 'التهانوي، الكشاف 2، 1332'),
  ('I will say what I mean here by the shadow of an arc. At one end of the arc, draw a perpendicular to the diameter through that end. The shadow is the part of this perpendicular cut off by the two diameters through the ends of the arc.', 'al-Ṭūsī, p. 126', 'المراد ههنا من ظل القوس هو ما يفصله قطران يمران بطرفى تلك القوس من العمود الخارج من احد طرفيها على القطر المار بذلك الطرف', 'الطوسي، ص 126')]),
 ('complement', 'tamām', 'تمام', [
  ('Let us call what an arc lacks to a quarter circle its complement, and what it lacks to a half circle its supplement.', B % 326, 'فلنسم قصور القوس عن ربع الدور تماما لها وقصورها عن نصف الدور تتمة لها', 'البيروني، القانون المسعودي، ص 326')]),
 ('pole', 'quṭb', 'قطب', [
  ('The *quṭb* is the pin of the hand mill ... The *quṭb* is also a star between the Kid and the two Calves, around which the sky turns.', J % 'vol. 1, p. 204', 'قطب الرحى ... والقطب: كوكب بين الجدي والفرقدين يدور عليه الفلك', 'الجوهري، الصحاح 1، 204'),
  ('What we call the pole of a circle is the point from which all lines to the circumference of that circle are equal.', 'Ibn al-Haytham, *On the Configuration of the World*, 11th century', 'والذي نسميه قطب الدائرة هي النقطة التي تكون كل الخطوط الخارجة منها إلى محيط تلك الدائرة متساوية', 'ابن الهيثم، مقالة في هيئة العالم')]),
 ('belt', 'minṭaqa', 'منطقة', [
  ('The belt of the signs is the girdle of the zodiac, the middle of the signs.', K % 243, 'منطقة البروج هي نطاق البروج ووسط البروج', 'الخوارزمي الكاتب، مفاتيح العلوم، ص 243')]),
 ('compound ratio', 'al-nisba al-muʾallafa', 'النسبة المؤلفة', [
  ('For the geometers, to compound ratios is to multiply the size of one ratio by the size of another, so that the compound ratio comes out.', T % 'vol. 1, p. 376', 'وتأليف النسبة عند المهندسين عبارة عن ضرب قدر نسبة في قدر نسبة أخرى لتحصل النسبة المؤلفة', 'التهانوي، الكشاف 1، 376')]),
 ('taken twice', 'muthannāt bi-l-takrīr', 'مثناة بالتكرير', [
  ('The ratio taken twice is what comes out when it is multiplied by itself, like half of a half.', T % 'vol. 2, p. 1688', 'والنسبة المثناة هي الحاصلة بضربها في نفسها كنصف النصف', 'التهانوي، الكشاف 2، 1688')]),
 ('procedure', 'muʾāmara', 'مؤامرة', [
  ('The *muʾāmara* is a paper in which the orders of a whole pay period are gathered, and at its end the ruler signs to approve them.', K % 83, 'والمؤامرة: عمل تجمع فيه الأوامر الخارجة في مدة أيام الطمع ويوقع السلطان في آخره بإجازة ذلك', 'الخوارزمي الكاتب، مفاتيح العلوم، ص 83')]),
 ('which is absurd', 'hādhā khalf', 'هذا خلف', [
  ('*Khalf* is bad talk. One says “this is *khalf*” of a saying that is no good. And there is the proverb: He kept silent about a thousand things, and then he talked nonsense.', 'Ibn Manẓūr, *Lisān al-ʿArab*, about 1300, vol. 9, p. 85', 'والخلف الرديء من القول؛ يقال: هذا خلف من القول أي رديء. ويقال في مثل: سكت ألفا ونطق خلفا', 'ابن منظور، لسان العرب 9، 85')]),
 ('perpendicular', 'ʿamūd', 'عمود', [
  ('The perpendicular is the line that, standing on another line, encloses a right angle with it.', K % 227, 'العمود: الخط الذي إذا قام على خط آخر أحاط معه بزاوية قائمة', 'الخوارزمي الكاتب، مفاتيح العلوم، ص 227'),
  ('The *ʿamūd* of a tent is of wood and stands upright in the middle.', H % 'vol. 2, p. 57', 'وعمود الخباء من خشب قائم في الوسط', 'الخليل، العين 2، 57')]),
 ('proof', 'burhān', 'برهان', [
  ('*Burhān* is to make an argument clear and plain.', H % 'vol. 4, p. 49', 'البرهان: بيان الحجة وإيضاحها', 'الخليل، العين 4، 49')]),
]
