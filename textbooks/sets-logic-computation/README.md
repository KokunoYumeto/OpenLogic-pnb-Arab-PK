# سیٹ، منطق، حساب

[![سیٹ، منطق، حساب](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/releases/latest/download/slc-pnb.png)](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/releases/latest/download/slc-screen-pnb.pdf)

_سیٹ، منطق، حساب_ رچرڈ زاک دی ماورائے منطق دی تعارفی درسی کتاب
_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_ دا پنجابی
(شاہ مکھی) ترجمہ اے۔ ایہ کتاب سادہ سیٹ نظریہ، پہلے درجے دی منطق، سیکوئنٹ
حساب تے فطری استنباط، تمامیت، محدود گواہی تے لووینہائم--سکولم دے قضیے،
ٹیورنگ مشیناں، تے رُکّن دے مسئلے تے پہلے درجے دی منطق دے ناقابلِ فیصلہ ہون
نوں سمیٹدی اے۔ ایہ اوہناں انڈرگریجویٹ طالب علماں لئی بنائی گئی اے جنہاں نوں
رسمی منطق دا کجھ پچھوکڑ حاصل اے، مثلاً اوہ جیہڑا
_[forall x](https://forallx.openlogicproject.org)_ مہیا کردی اے۔

- [سکرین نسخہ (PDF)](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/releases/latest/download/slc-screen-pnb.pdf)
- [چھپائی نسخہ (PDF)](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/releases/latest/download/slc-print-pnb.pdf)
- [سرورق (PDF)](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/releases/latest/download/slc-print-cover-pnb.pdf)

ایہ ترجمہ مصنوعی ذہانت نے کیتا اے تے کسے انسان نے ایہدی نظرثانی نہیں کیتی۔
ایس کتاب دا دیباچہ، باباں دے خلاصے تے اصطلاحاں دی فرہنگ Gemini 4 Neon
(Google) نے extra high effort نال ترجمہ کیتے نیں؛ باب [اوپن لاجک پروجیکٹ
دے پنجابی (شاہ مکھی) ترجمے](https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK/blob/main/README.md) (KokunoYumeto مجموعہ) دے باب
نیں، جیہدے README وچ اوہناں دا ترجمہ کرن والے ماڈل دسے گئے نیں۔

ایس فولڈر وچ صرف ایس کتاب دیاں اپنیاں LaTeX فائلاں تے تصویراں نیں۔ باقی
سارا مواد _[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_
تے اوہدے پنجابی (شاہ مکھی) ترجمے وچ اے۔

تیاری لئی:

- _Open Logic Text_ نوں
  [GitHub](https://github.com/OpenLogicProject/OpenLogic/) توں ڈاؤن لوڈ کرو،
  نال [تصویراں](https://github.com/OpenLogicProject/photos) نوں `assets/photos`
  وچ تے [پورٹریٹ](https://github.com/OpenLogicProject/portraits) نوں
  `assets/portraits` وچ رکھو۔
- پنجابی (شاہ مکھی) ترجمے نوں اوس کاپی وچ `locale/pnb` دے ناں نال کلون کرو۔
- `locale/pnb/textbooks/sets-logic-computation/` وچ
  `latexmk -r ../../latexmkrc slc-screen.tex` چلاؤ، یا صرف `make`۔ LuaLaTeX
  تے latexmk لوڑیندے نیں۔

git نال:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-pnb-Arab-PK.git pnb
cd pnb/textbooks/sets-logic-computation
latexmk -r ../../latexmkrc slc-screen.tex
```

`slc-screen.tex` سکرین اُتے پڑھن لئی رنگین نسخہ (`slc-screen-pnb.pdf`) تے

نسخ رسم الخط والے نسخے `slc-screen-naskh.tex`، `slc-print-naskh.tex` تے `slc-print-cover-naskh.tex` توں بندے نیں (`slc-screen-naskh-pnb.pdf`، `slc-print-naskh-pnb.pdf`، `slc-print-cover-naskh-pnb.pdf`)۔
`slc-print.tex` چھپائی لئی کالا تے چٹا نسخہ (`slc-print-pnb.pdf`) تیار کردی
اے۔ دونیں `slc.tex` نوں لوڈ کردیاں نیں جیہدے وچ اصل کتاب اے؛ ایہ اگوں
`locale/pnb/content/` توں ترجمہ شدہ متن شامل کردی اے۔

[![کریئیٹو کامنز لائسنس](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/)

[رچرڈ زاک](https://richardzach.org/) دی _[Sets, Logic, Computation](https://slc.openlogicproject.org/)_
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)
لائسنس ہیٹھ چھپدی اے؛ ایہ ترجمہ وی۔ سرورق تے تصویراں وچ پورٹریٹ میتھیو
لیڈبیٹر دے بنائے ہوئے نیں، CC BY-NC 4.0 لائسنس ہیٹھ؛ تصویراں دیاں اپنیاں
شرطاں نیں، جیہڑیاں تصویراں دے حوالیاں وچ دتیاں گئیاں نیں۔

---
title: 'سیٹ، منطق، حساب: ماورائے منطق دا اک کھلا تعارف'
lang: pnb
dir: rtl
author:
- Richard Zach
- Open Logic Project
description: |
  رچرڈ زاک دی ماورائے منطق دی کھلی درسی کتاب Sets, Logic, Computation دا مصنوعی ذہانت ولوں کیتا گیا پنجابی (شاہ مکھی) ترجمہ: پہلے درجے دی منطق دا ثبوت دا نظریہ تے نمونیاں دا نظریہ، تمامیت دا قضیہ، ٹیورنگ مشیناں نال قابلِ حسابیت تے پہلے درجے دی منطق دا ناقابلِ فیصلہ ہونا
---
