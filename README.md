# مكتبة sty للغة APL

مكتبة sty للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sty`.

## التثبيت

```
عمار مكتبة تحميل sty
```

أو من داخل مشروعك:

```apl
استورد sty
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sty`، فلازم تكون متسطبة:

```
pip install sty
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 27، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ستي_بريميتيف_ريجيستير` | `sty.primitive.Register` | دالة |
| `ستي_بريميتيف_ريجيستير_اس_قاموس` | `sty.primitive.Register.as_dict` | دالة |
| `ستي_بريميتيف_ريجيستير_اس_ناميدتوبل` | `sty.primitive.Register.as_namedtuple` | دالة |
| `ستي_بريميتيف_ريجيستير_انسخ` | `sty.primitive.Register.copy` | دالة |
| `ستي_بريميتيف_ريجيستير_ضبط_رجب_استدعاء` | `sty.primitive.Register.set_rgb_call` | دالة |
| `ستي_بريميتيف_ريجيستير_ضبط_رينديرفونك` | `sty.primitive.Register.set_renderfunc` | دالة |
| `ستي_بريميتيف_ريجيستير_ضبط_يغتبيت_استدعاء` | `sty.primitive.Register.set_eightbit_call` | دالة |
| `ستي_بريميتيف_ريجيستير_موت` | `sty.primitive.Register.mute` | دالة |
| `ستي_بريميتيف_ريجيستير_ونموت` | `sty.primitive.Register.unmute` | دالة |
| `ستي_بريميتيف_ستيل` | `sty.primitive.Style` | دالة |
| `ستي_ريجيستير_بج_ريجيستير` | `sty.register.BgRegister` | دالة |
| `ستي_ريجيستير_رس_ريجيستير` | `sty.register.RsRegister` | دالة |
| `ستي_ريجيستير_فج_ريجيستير` | `sty.register.FgRegister` | دالة |
| `ستي_ريجيستير_يف_ريجيستير` | `sty.register.EfRegister` | دالة |
| `ستي_رينديرتيب_رجب_بج` | `sty.rendertype.RgbBg` | دالة |
| `ستي_رينديرتيب_رجب_فج` | `sty.rendertype.RgbFg` | دالة |
| `ستي_رينديرتيب_ريندير_نوع` | `sty.rendertype.RenderType` | دالة |
| `ستي_رينديرتيب_سجر` | `sty.rendertype.Sgr` | دالة |
| `ستي_رينديرتيب_يغتبيت_بج` | `sty.rendertype.EightbitBg` | دالة |
| `ستي_رينديرتيب_يغتبيت_فج` | `sty.rendertype.EightbitFg` | دالة |
| `ستي_رينديرفونك_رجب_بج` | `sty.renderfunc.rgb_bg` | دالة |
| `ستي_رينديرفونك_رجب_فج` | `sty.renderfunc.rgb_fg` | دالة |
| `ستي_رينديرفونك_سجر` | `sty.renderfunc.sgr` | دالة |
| `ستي_رينديرفونك_يغتبيت_بج` | `sty.renderfunc.eightbit_bg` | دالة |
| `ستي_رينديرفونك_يغتبيت_فج` | `sty.renderfunc.eightbit_fg` | دالة |
| `ستي_ليب_موت` | `sty.lib.mute` | دالة |
| `ستي_ليب_ونموت` | `sty.lib.unmute` | دالة |
