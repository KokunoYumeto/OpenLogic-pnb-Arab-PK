# نامکملیت تے قابلِ حسابیت

رچرڈ زاک دی گوڈل دے نامکملیت دے قضیاں تے قابلِ حسابیت دے نظریے بارے درسی کتاب _[Incompleteness and Computability](https://ic.openlogicproject.org/)_ دا پنجابی (شاہ مکھی) ترجمہ اے، جیہڑی کیلگری یونیورسٹی دے Logic III کورس لئی اوپن لاجک پراجیکٹ اُتے مبنی تیار کیتی گئی۔ ایہ کتاب بازگشتی فنکشناں دے نظریے، نحو نوں عددی روپ دین، پہلے تے دوجے نامکملیت قضیے، حساب دے نمونیاں، دوجے درجے دی منطق، تے لامبڈا کیلکولس نوں سمیٹدی اے۔

ایہ ترجمہ مصنوعی ذہانت نے کیتا اے تے کسے انسان نے ایہدی نظرثانی نہیں کیتی۔ ایس کتاب دا دیباچہ، باباں دے خلاصے، اپنے حصے تے حصیاں تے باباں دے سرناویں Claude Opus 5.5 (Anthropic) نے effort xhigh نال ترجمہ کیتے نیں۔ باب [اوپن لاجک پراجیکٹ دے پنجابی (شاہ مکھی) ترجمے](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK) (KokunoYumeto مجموعہ) دے باب نیں، جیہدے README وچ اوہناں دا ترجمہ کرن والے ماڈل دسے گئے نیں۔

ایس فولڈر وچ صرف ایس کتاب دیاں اپنیاں LaTeX فائلاں نیں۔ باقی سارا مواد _[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ تے اوہدے پنجابی (شاہ مکھی) ترجمے وچ اے۔

تیاری لئی:

- _Open Logic Text_ نوں [GitHub](https://github.com/OpenLogicProject/OpenLogic/) توں ڈاؤن لوڈ کرو، نال [تصویراں](https://github.com/OpenLogicProject/photos) نوں `assets/photos` وچ تے [پورٹریٹ](https://github.com/OpenLogicProject/portraits) نوں `assets/portraits` وچ رکھو۔
- پنجابی (شاہ مکھی) ترجمے نوں اوس کاپی وچ `locale/pnb` دے ناں نال کلون کرو۔
- `locale/pnb/textbooks/incompleteness-computability/` وچ `latexmk -r ../../latexmkrc ic-screen.tex` چلاؤ، یا صرف `make`۔ LuaLaTeX تے latexmk لوڑیندے نیں۔

git نال:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK.git pnb
cd pnb/textbooks/incompleteness-computability
latexmk -r ../../latexmkrc ic-screen.tex
```

`ic-screen.tex` سکرین اُتے پڑھن لئی رنگین نسخہ (`ic-screen-pnb.pdf`) تے `ic-print.tex` چھپائی لئی کالا تے چٹا نسخہ (`ic-print-pnb.pdf`) تیار کردی اے۔ دونیں `ic.tex` نوں لوڈ کردیاں نیں جیہدے وچ اصل کتاب اے؛ ایہ اگوں `locale/pnb/content/` توں ترجمہ شدہ متن شامل کردی اے۔

نسخ رسم الخط والے نسخے `ic-screen-naskh.tex`، `ic-print-naskh.tex` تے `ic-print-cover-naskh.tex` توں بندے نیں (`ic-screen-naskh-pnb.pdf`، `ic-print-naskh-pnb.pdf`، `ic-print-cover-naskh-pnb.pdf`)۔

[![کریئیٹو کامنز لائسنس](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

[رچرڈ زاک](https://richardzach.org/) دی _[Incompleteness and Computability](https://ic.openlogicproject.org/)_ [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) لائسنس ہیٹھ چھپدی اے؛ ایہ ترجمہ وی ایسے لائسنس ہیٹھ اے۔

---
title: 'نامکملیت تے قابلِ حسابیت: گوڈل دے نامکملیت دے قضیاں دا اک کھلا تعارف'
lang: pnb
dir: rtl
author:
- Richard Zach
- Open Logic Project
description: |
  رچرڈ زاک دی کھلی درسی کتاب Incompleteness and Computability دا مصنوعی ذہانت ولوں کیتا گیا پنجابی (شاہ مکھی) ترجمہ: بازگشتی فنکشناں دا نظریہ، گوڈل دے نامکملیت دے قضیے، حساب دے نمونے، دوجے درجے دی منطق تے لامبڈا کیلکولس
---
