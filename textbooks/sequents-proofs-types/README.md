# سیکوئنٹ، ثبوت، نوعاں

ثبوت دے نظریے بارے درسی کتاب _[Sequents, Proofs, Types](https://builds.openlogicproject.org/textbooks/sequents-proofs-types/)_ دا پنجابی (شاہ مکھی) ترجمہ اے، جیہڑی اوپن لاجک پراجیکٹ اُتے مبنی اے۔ ایہ کتاب اجے بہت حد تک زیرِ تکمیل اے!

ایہ ترجمہ مصنوعی ذہانت نے کیتا اے تے کسے انسان نے ایہدی نظرثانی نہیں کیتی۔ ایس کتاب دا دیباچہ، تعارف تے حصیاں تے باباں دے سرناویں Claude Opus 5.5 (Anthropic) نے effort xhigh نال ترجمہ کیتے نیں۔ باب [اوپن لاجک پراجیکٹ دے پنجابی (شاہ مکھی) ترجمے](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK) (KokunoYumeto مجموعہ) دے باب نیں، جیہدے README وچ اوہناں دا ترجمہ کرن والے ماڈل دسے گئے نیں۔

ایس فولڈر وچ صرف ایس کتاب دیاں اپنیاں LaTeX فائلاں نیں۔ باقی سارا مواد _[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ تے اوہدے پنجابی (شاہ مکھی) ترجمے وچ اے۔

تیاری لئی:

- _Open Logic Text_ نوں [GitHub](https://github.com/OpenLogicProject/OpenLogic/) توں ڈاؤن لوڈ کرو، نال [تصویراں](https://github.com/OpenLogicProject/photos) نوں `assets/photos` وچ تے [پورٹریٹ](https://github.com/OpenLogicProject/portraits) نوں `assets/portraits` وچ رکھو۔
- پنجابی (شاہ مکھی) ترجمے نوں اوس کاپی وچ `locale/pnb` دے ناں نال کلون کرو۔
- `locale/pnb/textbooks/sequents-proofs-types/` وچ `latexmk -r ../../latexmkrc spt-screen.tex` چلاؤ، یا صرف `make`۔ LuaLaTeX تے latexmk لوڑیندے نیں۔

git نال:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK.git pnb
cd pnb/textbooks/sequents-proofs-types
latexmk -r ../../latexmkrc spt-screen.tex
```

`spt-screen.tex` سکرین اُتے پڑھن لئی رنگین نسخہ (`spt-screen-pnb.pdf`) تے `spt-print.tex` چھپائی لئی کالا تے چٹا نسخہ (`spt-print-pnb.pdf`) تیار کردی اے۔ دونیں `spt.tex` نوں لوڈ کردیاں نیں جیہدے وچ اصل کتاب اے؛ ایہ اگوں `locale/pnb/content/` توں ترجمہ شدہ متن شامل کردی اے۔

نسخ رسم الخط والے نسخے `spt-screen-naskh.tex`، `spt-print-naskh.tex` تے `spt-print-cover-naskh.tex` توں بندے نیں (`spt-screen-naskh-pnb.pdf`، `spt-print-naskh-pnb.pdf`، `spt-print-cover-naskh-pnb.pdf`)۔

[![کریئیٹو کامنز لائسنس](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

[رچرڈ زاک](http://richardzach.org/) دی _[Sequents, Proofs, Types](https://builds.openlogicproject.org/textbooks/sequents-proofs-types/)_ [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) لائسنس ہیٹھ چھپدی اے؛ ایہ ترجمہ وی ایسے لائسنس ہیٹھ اے۔

---
title: 'سیکوئنٹ، ثبوت، نوعاں: ثبوت دے نظریے دا اک کھلا تعارف'
lang: pnb
dir: rtl
author:
- Open Logic Project
description: |
  ثبوت دے نظریے بارے کھلی درسی کتاب Sequents, Proofs, Types دا مصنوعی ذہانت ولوں کیتا گیا پنجابی (شاہ مکھی) ترجمہ، اوپن لاجک پراجیکٹ اُتے مبنی
---
