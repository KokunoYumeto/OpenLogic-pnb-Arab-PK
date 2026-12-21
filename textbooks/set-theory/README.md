# سیٹ نظریہ: اک کھلا تعارف

ٹم بٹن دی کتاب _[Set Theory: An Open Introduction](https://st.openlogicproject.org/)_ دا پنجابی (شاہ مکھی) ترجمہ اے، جیہڑی سیٹ نظریے دے فلسفے دا اک مختصر تعارف اے۔ ایہ اوہناں طالب علماں لئی لکھی گئی اے جنہاں نوں منطق دا تھوڑا پچھوکڑ تے ہائی سکول دی کجھ ریاضی آؤندی اے۔ ایس کتاب دے انت تک، ایہنوں پڑھن والے طالب علماں نوں شاید ایہناں گلاں دی سمجھ آ جاوے: سیٹ نظریہ کیوں وجود وچ آیا؛ ریاضی دے وڈے حصیاں نوں سیٹ نظریہ + حساب تک کیویں گھٹایا جاوے؛ حساب نوں سیٹ نظریے وچ کیویں سمویا جاوے؛ سیٹ دا مجموعی مرحلہ وار تصور اصل وچ کیہ اے؛ تے ZFC دے مسلّمیاں دا جواز دین دی کوشش کیویں کیتی جا سکدی اے۔ متن دا بہتا مواد [ٹم بٹن](http://www.nottub.com/) دی _Open Set Theory_ توں آیا اے۔

ایہ ترجمہ مصنوعی ذہانت نے کیتا اے تے کسے انسان نے ایہدی نظرثانی نہیں کیتی۔ ایس کتاب دا دیباچہ، اپنے حصے تے حصیاں تے باباں دے سرناویں Claude Opus 5.5 (Anthropic) نے effort xhigh نال ترجمہ کیتے نیں۔ باب [اوپن لاجک پراجیکٹ دے پنجابی (شاہ مکھی) ترجمے](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK) (KokunoYumeto مجموعہ) دے باب نیں، جیہدے README وچ اوہناں دا ترجمہ کرن والے ماڈل دسے گئے نیں۔

ایس فولڈر وچ صرف ایس کتاب دیاں اپنیاں LaTeX فائلاں نیں۔ باقی سارا مواد _[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ تے اوہدے پنجابی (شاہ مکھی) ترجمے وچ اے۔

تیاری لئی:

- _Open Logic Text_ نوں [GitHub](https://github.com/OpenLogicProject/OpenLogic/) توں ڈاؤن لوڈ کرو، نال [تصویراں](https://github.com/OpenLogicProject/photos) نوں `assets/photos` وچ تے [پورٹریٹ](https://github.com/OpenLogicProject/portraits) نوں `assets/portraits` وچ رکھو۔
- پنجابی (شاہ مکھی) ترجمے نوں اوس کاپی وچ `locale/pnb` دے ناں نال کلون کرو۔
- `locale/pnb/textbooks/set-theory/` وچ `latexmk -r ../../latexmkrc settheory-screen.tex` چلاؤ، یا صرف `make`۔ LuaLaTeX تے latexmk لوڑیندے نیں۔

git نال:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK.git pnb
cd pnb/textbooks/set-theory
latexmk -r ../../latexmkrc settheory-screen.tex
```

`settheory-screen.tex` سکرین اُتے پڑھن لئی رنگین نسخہ (`settheory-screen-pnb.pdf`) تیار کردی اے۔ ایہ `settheory.tex` نوں لوڈ کردی اے جیہدے وچ اصل کتاب اے؛ ایہ اگوں `locale/pnb/content/` توں ترجمہ شدہ متن شامل کردی اے۔

نسخ رسم الخط والے نسخے `settheory-screen-naskh.tex`، `settheory-print-naskh.tex` تے `settheory-print-cover-naskh.tex` توں بندے نیں (`settheory-screen-naskh-pnb.pdf`، `settheory-print-naskh-pnb.pdf`، `settheory-print-cover-naskh-pnb.pdf`)۔

[![کریئیٹو کامنز لائسنس](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

[ٹم بٹن](http://nottub.com/) دی _[Set Theory](https://st.openlogicproject.org/)_ [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) لائسنس ہیٹھ چھپدی اے؛ ایہ ترجمہ وی ایسے لائسنس ہیٹھ اے۔

---
title: 'سیٹ نظریہ: اک کھلا تعارف'
lang: pnb
dir: rtl
author:
- Tim Button
- Open Logic Project
description: |
  ٹم بٹن دی سیٹ نظریے تے اوہدے فلسفے بارے کھلی درسی کتاب Set Theory دا مصنوعی ذہانت ولوں کیتا گیا پنجابی (شاہ مکھی) ترجمہ
---
