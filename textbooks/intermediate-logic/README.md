# درمیانی منطق

مائیکل ہیلٹ تے رچرڈ زاک دی درسی کتاب _[Intermediate Logic](https://builds.openlogicproject.org/textbooks/intermediate-logic/)_ دا پنجابی (شاہ مکھی) ترجمہ اے، جیہڑی میک گل یونیورسٹی دے Intermediate Logic کورس لئی اوپن لاجک پراجیکٹ اُتے مبنی تیار کیتی گئی۔ ایہ کتاب بنیادی سیٹ نظریے، پہلے درجے دی منطق، تے گوڈل دے نامکملیت دے قضیاں نوں سمیٹدی اے۔

ایہ ترجمہ مصنوعی ذہانت نے کیتا اے تے کسے انسان نے ایہدی نظرثانی نہیں کیتی۔ ایس کتاب دا باب «ایس کتاب بارے»، باباں دے خلاصے 15 تے 18، تارسکی تے لوب دے قضیاں والا حصہ، تے حصیاں تے باباں دے سرناویں Claude Opus 5.5 (Anthropic) نے effort xhigh نال ترجمہ کیتے نیں۔ باباں دے خلاصے 1 توں 4، 6 توں 8 تے 10 توں 12 _[Sets, Logic, Computation](https://slc.openlogicproject.org/)_ دے پنجابی خلاصے نیں، جیہڑے Gemini 4 Neon (Google) نے extra high effort نال ترجمہ کیتے سن۔ خلاصے 14، 16، 17 تے 19 دا انگریزی متن _نامکملیت تے قابلِ حسابیت_ دے خلاصیاں 1، 3، 4 تے 7 والا ای اے، تے اوہناں دا ترجمہ وی اوہی اے، جیہڑا Claude Opus 5.5 (Anthropic) نے effort xhigh نال کیتا اے۔ باب [اوپن لاجک پراجیکٹ دے پنجابی (شاہ مکھی) ترجمے](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK) (KokunoYumeto مجموعہ) دے باب نیں، جیہدے README وچ اوہناں دا ترجمہ کرن والے ماڈل دسے گئے نیں۔

ایس فولڈر وچ صرف ایس کتاب دیاں اپنیاں LaTeX فائلاں نیں۔ باقی سارا مواد _[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ تے اوہدے پنجابی (شاہ مکھی) ترجمے وچ اے۔

تیاری لئی:

- _Open Logic Text_ نوں [GitHub](https://github.com/OpenLogicProject/OpenLogic/) توں ڈاؤن لوڈ کرو، نال [تصویراں](https://github.com/OpenLogicProject/photos) نوں `assets/photos` وچ تے [پورٹریٹ](https://github.com/OpenLogicProject/portraits) نوں `assets/portraits` وچ رکھو۔
- پنجابی (شاہ مکھی) ترجمے نوں اوس کاپی وچ `locale/pnb` دے ناں نال کلون کرو۔
- `locale/pnb/textbooks/intermediate-logic/` وچ `latexmk -r ../../latexmkrc il-screen.tex` چلاؤ، یا صرف `make`۔ LuaLaTeX تے latexmk لوڑیندے نیں۔

git نال:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK.git pnb
cd pnb/textbooks/intermediate-logic
latexmk -r ../../latexmkrc il-screen.tex
```

`il-screen.tex` سکرین اُتے پڑھن لئی رنگین نسخہ (`il-screen-pnb.pdf`) تے `il-print.tex` چھپائی لئی کالا تے چٹا نسخہ (`il-print-pnb.pdf`) تیار کردی اے۔ دونیں `il.tex` نوں لوڈ کردیاں نیں جیہدے وچ اصل کتاب اے؛ ایہ اگوں `locale/pnb/content/` توں ترجمہ شدہ متن شامل کردی اے۔

نسخ رسم الخط والے نسخے `il-screen-naskh.tex`، `il-print-naskh.tex` تے `il-print-cover-naskh.tex` توں بندے نیں (`il-screen-naskh-pnb.pdf`، `il-print-naskh-pnb.pdf`، `il-print-cover-naskh-pnb.pdf`)۔

[![کریئیٹو کامنز لائسنس](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

[مائیکل ہیلٹ](https://www.mcgill.ca/philosophy/michael-frank-hallett) تے [رچرڈ زاک](https://richardzach.org/) دی _[Intermediate Logic](https://builds.openlogicproject.org/textbooks/intermediate-logic/)_ [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) لائسنس ہیٹھ چھپدی اے؛ ایہ ترجمہ وی ایسے لائسنس ہیٹھ اے۔

---
title: 'درمیانی منطق: اک کھلا تعارف'
lang: pnb
dir: rtl
author:
- Michael Hallett
- Richard Zach
- Open Logic Project
description: |
  مائیکل ہیلٹ تے رچرڈ زاک دی کھلی درسی کتاب Intermediate Logic دا مصنوعی ذہانت ولوں کیتا گیا پنجابی (شاہ مکھی) ترجمہ: بنیادی سیٹ نظریہ، پہلے درجے دی منطق تے گوڈل دے نامکملیت دے قضیے
---
