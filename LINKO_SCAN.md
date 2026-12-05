# Linko scan - curated links (batch 1, 6 Dec 2026)

Collected by Instinct from LinkedIn and public sources on 6 Dec 2026. Every entry links to the project's own page, keeps its author's licence, and was opened and checked before listing. This repository only contains links and notes; the code and data stay with their authors.

The machine-readable versions (CSV: items, ideas, designs, dedupe index, knowledge lines, Arabic summary) are in the Drive folder `Ziko project / LINKO_SCAN`: https://drive.google.com/drive/folders/1eJNTwk-GY9NDsOuI09nfEX4sxPeWbpeD

## Tools (10)

- **Sec Interp (QGIS plugin)** - يبني مقطع جيولوجي من خط بقمتين: يسحب طبوغرافيا DEM ويسقط عليه وحدات الجيولوجيا والقياسات التركيبية وياقات الحفر ومساراتها ومجالات العينات، ويصدّر CSV/SHP/DXF/PDF/SVG/PNG. ده بالظبط اللي بنعمله باليد في مقاطع التقارير. Licence: مجاني، GPL-2.0-or-later. https://plugins.qgis.org/plugins/sec_interp/
- **qgSurf (QGIS plugin)** - يحسب اتجاه وميل سطح جيولوجي من 3 نقاط أو أكثر، وتقاطع مستوى جيولوجي مع الطبوغرافيا، والمسافة بين نقطة ومستوى، وستيريونت، ومقاطع. Licence: مجاني (المصدر على GitLab). https://plugins.qgis.org/plugins/qgSurf/
- **swissgeol boreholes suite** - منصة مفتوحة المصدر (C#/TypeScript) لإدارة وأرشفة وعرض بيانات الحفر على مستوى هيئة مساحة وطنية (boreholes.swissgeol.ch)؛ نموذج لتنظيم حفر بآلاف السجلات مع طبقات ووثائق. Licence: مجاني، MIT. https://github.com/swisstopo/swissgeol-boreholes-suite
- **PyGSLIB** - غلّف مكتبة GSLIB (فورتران) في بايثون: فاريوجرام، كريجنج (kt3d)، محاكاة (sgs, sis)، تقدير موارد بمعايير صناعية. Licence: مجاني، MIT. https://github.com/opengeostat/pygslib
- **GeostatsPy** - مكتبة تعليمية-عملية: فاريوجرام، نماذج، كريجنج، declustering، محاكاة، تحليل بيانات مكانية، بأمثلة نوتبوك. Licence: مجاني، MIT. https://github.com/GeostatsGuy/GeostatsPy
- **dhcomp** - كود صغير لعمل composite لمجالات العينات (طول ثابت أو حدود جيولوجية) من جداول الحفر. Licence: مجاني، MIT. https://github.com/FractalGeoAnalytics/dhcomp
- **dh2loop** - يستخرج من بيانات الحفر (ليثولوجيا، تحاليل، تراكيب) مدخلات جاهزة لمكتبة LoopStructural للنمذجة الضمنية. Licence: مجاني، MIT. https://github.com/Loop3D/dh2loop
- **ModEM** - نظام انفيرجن ثلاثي الأبعاد لبيانات EM/MT، مفتوح المصدر، مستخدم أكاديمياً على نطاق واسع. Licence: مفتوح المصدر بترخيص خاص (Other) - يُقرأ قبل الاستخدام التجاري. https://github.com/magnetotellurics/ModEM
- **vtk_geostat** - كريجنج/تقدير في نوتبوك مع VTK: يشتغل مع أي محرك استيفاء ويعرض النتيجة ثلاثية الأبعاد. Licence: مجاني، Apache-2.0. https://github.com/pemn/vtk_geostat
- **geol_qmaps (WAXI / CET-UWA)** - قالب QGIS لرسم الخرائط الحقلية (WAXI): استيراد بيانات حقلية قديمة، تحضير الحملة، ومعالجة بعد الحملة. Licence: مجاني (إضافة QGIS). https://plugins.qgis.org/plugins/geol_qmaps/

## Open data (5)

- **USGS ScienceBase API (+ sciencebasepy)** - واجهة برمجية للوصول لآلاف عناصر بيانات USGS (جيوفيزيا، خرائط، تقارير) وتحميل ملفاتها آلياً، مع مكتبة بايثون sciencebasepy. Licence: مجاني، داتا عامة. https://www.usgs.gov/sciencebase-instructions-and-documentation/api-and-web-services
- **BGS OGC API** - خدمة OGC API تعرض مجموعات: جيولوجيا الأساس 625k، الفوالق، القواطع، الرواسب السطحية، وخرائط ممسوحة 1:1M و1:500k و1:250k. Licence: مجاني (استخدام عام مع نسبة للمصدر). https://ogcapi.bgs.ac.uk/collections
- **Geoscience Australia National Geophysical Grids (WCS/WMS)** - شبكات مغناطيسية وجاذبية وراديومترية على كل أستراليا، تُسحب مباشرة كـ WCS/WMS إلى QGIS. Licence: مجاني، داتا حكومية مفتوحة. https://ecat.ga.gov.au/geonetwork/srv/api/records/e49f3b62-01c3-474c-b731-ad35c69fe72d
- **WAMEX (Western Australia Mineral Exploration Reports)** - نظام تقارير الاستكشاف في غرب أستراليا: بحث بالسنة/المادة/الشركة وتحميل تقارير الحفر والتحاليل (سجلات، شهادات) مجاناً. Licence: مجاني، تقارير عامة. https://wamex.dmp.wa.gov.au/Wamex/Home/HomePage
- **MEND / NEDEM report library** - مكتبة تقارير كندية عن تصريف الصخور الحمضي، جيوكيمياء المخلفات، واستقرار سدود المخلفات (مثال: تقرير SRK عن العمليات الجيوكيميائية وتأثيرها على استقرار TSF). Licence: مجاني، تقارير عامة. https://mend-nedem.org/mend-report/

## References and methods (5)

- **Practical applications of QA/QC in mineral exploration (review, 2024)** - مراجعة للممارسات الدولية الموصى بها في QA/QC للاستكشاف والتقدير والتعدين: معايير، بلانكات، تكرارات، حدود القبول، وكيف تُوثّق. مجاني (PDF متاح للتحميل). https://www.lyellcollection.org/doi/pdf/10.1144/geochem2023-046?download=true
- **CIM Mineral Exploration Best Practice Guidelines (2018)** - الدليل الكندي لممارسات الاستكشاف: توثيق الحفر، القياسات، التحاليل، الإفصاح. مجاني (PDF). https://www.bcsc.bc.ca/-/media/PWS/Resources/For_Companies/Mining/CIM-Mineral-Exploration-Best-Practices-Guidelines-November-23-2018.pdf
- **Desurveying Drillholes (2024, open access)** - بحث يحسب مسار الحفرة واتجاهها بطرق مختلفة ويقيس أثر الطول وعدم تجانس الصخر على الانحراف. مجاني (open access PDF). https://orca.cardiff.ac.uk/id/eprint/172394/1/1-s2.0-S0098300424001675-main.pdf
- **3-D inversion of magnetic data based on L1-L2 norm regularization (open access)** - طريقة انفيرجن ثلاثي الأبعاد بمزيج L1/L2: تحافظ على حدود حادة مع استقرار الحل، مع مقارنة بالتظميم الكلاسيكي. مجاني (open access). https://link.springer.com/article/10.1186/s40623-019-1052-4
- **A Review of Mineral Prospectivity Mapping Using Deep Learning (2024)** - مراجعة لطرق رسم الاحتمالية المعدنية بالتعلم العميق: المدخلات، التدريب، التقييم، والأخطاء الشائعة. مجاني (MDPI open access). https://www.mdpi.com/2075-163X/14/10/1021

## Field photos with a clear licence (5)

Each photo needs its credit line and licence link wherever it is used. CC BY-SA images stay under the same licence when modified.

- **Drill core boxes, Onkalo (Olkiluoto, Finland)** - صناديق كور خشبية كاملة والكور مرصوف في صفوف، إضاءة نظيفة، 4200×2800. Licence: CC BY-SA 4.0 - استخدام مع نسبة للمصور kallerna ورابط الترخيص وبنفس الترخيص. https://commons.wikimedia.org/wiki/File:Drill_core_boxes_Onkalo_2.jpg
- **Drill core (Bohrkern) close-up** - صورة قريبة عالية الدقة 8174×4350 لكور حفر كامل التفاصيل. Licence: CC BY-SA 4.0 - نسبة للمصور Hannes Grobe. https://commons.wikimedia.org/wiki/File:05Bohrkern_hg.jpg
- **Løkken drill core archive (Norway)** - رفوف أرشيف كور حقيقي في مستودع (Løkken، النرويج)، 3400×5105. Licence: CC BY-SA 4.0 - نسبة للمصور kallerna. https://commons.wikimedia.org/wiki/File:L%C3%B8kken_drill_core_archive_1.jpg
- **Folded Himalayan rock layers, Kali Gandaki (Nepal)** - طيَّات كبيرة واضحة في طبقات رسوبية، 5472×3648، إضاءة نهارية. Licence: CC BY 2.0 - نسبة للمصور Jean-Marie Hullot. https://commons.wikimedia.org/wiki/File:Folded_Himalayan_Rock_Layers_at_Kali_Gandaki_in_Nepal_2014.jpg
- **Folded strata, Pay-Khoy Ridge (Russia)** - طيَّات في طبقات عند نهاية جبال الأورال، 4000×3000، من أرشيف imaggeo التابع لـ EGU. Licence: CC BY 3.0 - نسبة للمصور Sergey Kotov (imaggeo.egu.eu). https://commons.wikimedia.org/wiki/File:Folded_Strata_of_Pay-Khoy_Ridge_in_Russia.jpg

## Interface patterns worth copying (10)

- **Slicer ديناميكي (قطع المشهد في أي اتجاه)** (Seequent Leapfrog Geo) - زر واحد يضيف مستوى قطع للمشهد، وتقدر ترسم خط القطع بالسحب في المشهد نفسه؛ فيه اتجاهات قطع ومجموعات slicer محفوظة واختصارات. القطع بيتحرك لحظياً وبيخفي اللي قدامه، فتشوف جوه الجسم بدل ما تخفيه وتظهره. Apply as: زرار "Slicer" في شاشة الجيوفيور: مستوى تفاعلي تقدر تحركه بالماوس أو بمفاتيح السهم، ويخفي كل اللي قبله (سطح، مجسم، حفر) مع إمكانية حفظ "مجموعة قطع" لكل مشروع. https://help.seequent.com/Geo/2025.3/en-GB/Content/basics/slicer.htm
- **Time playback بشريط زمني فيه توزيع البيانات** (kepler.gl) - شريط تشغيل أسفل الخريطة: رسم توزيع للنقاط على الزمن، ونافذة زمنية متحركة بعرض متغير، سرعات 1x/2x/4x، وتكبير التايم لاين بعجلة الماوس أو pinch، ومحور Y مخصص (مثلاً مسافة/زمن). الحركة بتخدم قراءة الحدث مش زينة. Apply as: شريط زمني في الجيوفيور/الأطلس يشغّل تطور حملة الحفر: نقاط الياقات تظهر سنة بسنة (2007 ثم 2008)، وتحت الشريط هيستوجرام لعدد الحفر، بسرعات 1x/2x/4x وتحكم بعجلة الماوس. https://docs.kepler.gl/docs/user-guides/h-playback
- **انضباط تحديث البيانات على GPU (بدل إعادة بناء كل شيء)** (deck.gl) - الوثيقة تقول إن أغلى خطوة هي إعادة بناء GPU buffers لما كائن البيانات يتغير؛ مليون نقطة تفضل 60 إطار في الثانية طول السحب والتكبير، والأداء ينزل لو البيانات اتبدلت من غير داعي. الحل: نفس كائن البيانات + تحديث attributes فقط + تجميع (aggregation) بدل رسم كل نقطة. Apply as: في عارض الحفر: نفصل الطبقات الثابتة (طبوغرافيا، حدود) عن المتغيرة (تحديد، فلتر)، ونحدّث بالـ attribute بدل ما نعيد بناء المصفوفة، ونستخدم تجميع للنقاط لما نكبّر لبره. https://deck.gl/docs/developer-guide/performance
- **عرض سحابات نقطية ضخمة بالتحميل التدريجي (out-of-core)** (Potree) - عارض WebGL لسحابات نقطية ضخمة: بيحمّل الأجزاء اللي في الشاشة بس بمستويات تفاصيل، فالملف ممكن يكون جيجابايتات ويفتح في المتصفح. Apply as: عرض DEM عالي الدقة أو مسح ليدار أو سحابة نقاط حقلية جوه الجيوفيور بتحميل تدريجي، بدل تنزيل الملف كله على جهاز المستخدم. https://github.com/potree/potree
- **صندوق قص تفاعلي + استخراج شرائح** (CloudCompare) - صندوق قص بيتظبط بالسحب أو بالأرقام، وتختار شريحة واحدة أو غلاف أو كنتورات، وتصدّر شرائح متعددة مرة واحدة. القص أداة قراءة مش مجرد عرض. Apply as: أداة "قص صندوق" على طبقة الحفر: ترسم الصندوق بالسحب فتشوف الياقات والمجالات جواه بس، وتصدّر الشرائح (CSV/DXF) لبرنامج تاني. https://www.cloudcompare.org/doc/wiki/index.php/Cross_Section
- **أوامر modal + بحث أوامر موحّد + تعديل آخر عملية** (Blender) - أي أمر بيشتغل modal: Esc أو كليك يمين يلغي، Enter أو كليك شمال يأكد؛ وفي "Menu Search" تكتب اسم الأمر وتلاقيه؛ و"Adjust Last Operation" بيعدّل إعدادات آخر عملية بعد تنفيذها بدون تراجع. Apply as: في كل برامجنا: أي أداة (قص، رسم، تحديد) تشتغل modal بـ Esc للإلغاء وEnter للتأكيد، ولوحة أوامر (Ctrl+K) تبحث بالعربي والإنجليزي، ولوحة "آخر عملية" تعدّل القيمة بعد التنفيذ. https://docs.blender.org/manual/en/latest/interface/operators.html
- **Slider بمفاتيح دقة (Ctrl خشن / Shift دقيق)** (Blender) - السلايدر بيتحرك بالسحب، وCtrl يخليه يقفز بنسب (10%) وShift يديه دقة أعلى؛ تفصيلة صغيرة بتخلي الضبط السريع والدقيق ممكن بنفس الأداة. Apply as: أي سلايدر عندنا (شفافية الطبقة، مقياس الرسم، عتبة القص، عيار الشاذة) يبقى معاه Ctrl للقفزات وShift للدقة، مع إظهار القيمة الرقمية جنبه. https://docs.blender.org/manual/en/latest/interface/operators.html
- **شاشات متعددة مربوطة + مقارنة جنب بجنب** (ParaView) - Views متعددة في نفس الشاشة (Render، Slice، Quad) ومؤشر/تحديد واحد بيأثر في الكل، وComparative Views بتولّد نسخ من نفس الشاشة لتغيير معامل ومقارنة النتيجة جنب بعض. Apply as: في الماجكس: شاشة 2×2 (خريطة، مقطع، موديل ثلاثي، منحنى) بمؤشر مشترك، وشاشة مقارنة تشغّل نفس الانفيرجن بتنظيمين أو عمق وزن مختلف وتشوف الفرق جنب بجنب. https://docs.paraview.org/en/latest/UsersGuide/displayingData.html
- **مشاهد ثلاثية الأبعاد محفوظة بأسماء واختصار** (QGIS) - مشهد الـ3D بيتحفظ جوه المشروع نفسه (حتى لو مقفول) ويتفتح من قائمة، مع اختصار إنشاء (Ctrl+Alt+M) وأدوات كاميرا (pan، zoom full) وتعريف مشهد كرة أرضية أو مسطح. Apply as: الجيوفيور يحفظ "كاميرات" بأسماء لكل مشروع (نظرة عامة، مقطع الشمال، المنجم) مع اختصار رجوع سريع، والمشهد يفضل محفوظ مع المشروع. https://docs.qgis.org/4.4/en/docs/user_manual/map_views/3d_map_view.html
- **صفحة اختصارات معلنة لكل أداة** (CloudCompare) - كل أداة ليها قسم Shortcuts في الوثائق (مثلاً Shift+سحب للقص، مفاتيح للتبديل بين وضع المضلع والمستطيل)، فالمستخدم المحترف يشتغل من غير ما يسيب الماوس. Apply as: صفحة اختصارات واحدة لكل برنامج (وكارت PDF للطباعة) بنفس المنطق: نفس المفتاح يعمل نفس الحاجة في زيكو وماجكس وجيوفيور. https://www.cloudcompare.org/doc/wiki/index.php/Interactive_Segmentation_Tool

## Ideas we can build (12)

- **باني مقاطع في الجيوفيور بنفس منطق Sec Interp: تختار خط، يسحب DEM والجيولوجيا والحفر والقياسات ويرسم المقطع ويصدّر DXF/PDF** - for جيوفيور, effort متوسط. First step: تشغيل Sec Interp على مشروع CA51 وتصدير مقطع DXF ومقارنته بمقطع من التقرير لنفس الخط Source: https://plugins.qgis.org/plugins/sec_interp/
- **مسار كامل من جداول الحفر إلى موديل ضمني: dh2loop يجهّز المدخلات وLoopStructural يبني السطح** - for جديد (برنامج النمذجة الضمنية), effort متوسط. First step: تشغيل dh2loop على جداول CA143 وتسجيل الوقت والأخطاء وعدد الوحدات الناتجة Source: https://github.com/Loop3D/dh2loop
- **خطوة compositing إلزامية قبل أي تقدير، بكود dhcomp أو بمنطقه** - for الزيكو والفاليديتور, effort صغير. First step: عمل composite بطول 1 م على ASSAY لـ CA142 ومقارنة الإحصاء قبل وبعد Source: https://github.com/FractalGeoAnalytics/dhcomp
- **إضافة declustering و anisotropy للزيكو، مع GeostatsPy كمرجع تحقق** - for زيكو, effort متوسط. First step: تنفيذ cell declustering واختباره على عينات CA141 ومقارنة الأوزان بالتوزيع الخام Source: https://github.com/GeostatsGuy/GeostatsPy
- **قائمة تحقق QA/QC في الفاليديتور مبنية على مراجعة 2024 ودليل CIM** - for الفاليديتور, effort متوسط. First step: استخراج 12 بند من المراجعة وتحويلها لقواعد فحص قابلة للتشغيل Source: https://www.lyellcollection.org/doi/pdf/10.1144/geochem2023-046?download=true
- **قسم QA/QC ثابت في TEST_REPORT لكل حزمة (قالب جاهز): إيه اللي التقرير بيوثقه، وإيه اللي ناقص، وليه** - for مكتبة الحفر, effort صغير. First step: كتابة QAQC_SECTION.md وإضافته لأول حزمة جديدة قبل التسليم Source: https://www.lyellcollection.org/doi/pdf/10.1144/geochem2023-046?download=true
- **توسيع المكتبة لأستراليا عبر WAMEX (بدل كيبيك بس)** - for مكتبة الحفر, effort كبير. First step: فحص 3 تقارير ذهب من WAMEX ضد الفهرس وتحميل واحد تجربة Source: https://wamex.dmp.wa.gov.au/Wamex/Home/HomePage
- **اختبار الماجكس على شبكة مغناطيسية حقيقية واسعة من GA بدل بيانات صناعية** - for ماجكس, effort متوسط. First step: سحب شبكة TMI لقطاع صغير كـ WCS وتشغيل انفيرجن 2.5D ومقارنة النتيجة بالخريطة المنشورة Source: https://ecat.ga.gov.au/geonetwork/srv/api/records/e49f3b62-01c3-474c-b731-ad35c69fe72d
- **سجل حقوق صور موحّد (CREDITS.csv) للصور الميدانية بترخيص واضح، مع قالب نسبة جاهز** - for كتب/أطلس, effort صغير. First step: إنشاء CREDITS.csv وتحميل الخمس صور الجاهزة في فولدر الأطلس مع سطر النسبة Source: https://commons.wikimedia.org/wiki/File:Drill_core_boxes_Onkalo_2.jpg
- **جدول مقارنة طرق حساب مسار الحفرة الثلاثة على حفرة منحنية عندنا (أرقام بالأمتار)** - for زيكو وكتب, effort صغير. First step: حساب المواقع بالطرق الثلاث لحفرة COM-11-642 (719 م، انحراف كبير) ومقارنة الفرق Source: https://orca.cardiff.ac.uk/id/eprint/172394/1/1-s2.0-S0098300424001675-main.pdf
- **فيديو قصير (60-90 ثانية) يشرح الطيّات بالصورتين الملتقطتين، بترخيص واضح ونسبة على الشاشة** - for فيديوهات, effort صغير. First step: كتابة سكربت 8 جمل وتجربة تركيب الصورتين مع النسبة Source: https://commons.wikimedia.org/wiki/File:Folded_Himalayan_Rock_Layers_at_Kali_Gandaki_in_Nepal_2014.jpg
- **أول تجربة prospectivity mapping على منطقة عندنا بطبقات معروفة (مغناطيسية، جيوكيم، فوالق، ليثولوجيا)** - for جديد, effort كبير. First step: تجميع 5 طبقات raster/vector لمنطقة واحدة في شبكة واحدة وقياس الاتساق Source: https://www.mdpi.com/2075-163X/14/10/1021

## Not included

Photos found on LinkedIn are candidates only: a LinkedIn post is the author's copyright, so nothing is used before the owner gives written permission. Candidates are tracked in the dedupe index, not here.
