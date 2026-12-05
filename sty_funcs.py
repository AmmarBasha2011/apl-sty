"""مولّد تلقائياً — مكتبة sty لـ APL.

مكتبة sty للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sty، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STY_FUNCS = {
    "ستي_بريميتيف_ريجيستير": "sty.primitive.Register",
    "ستي_بريميتيف_ريجيستير_اس_قاموس": "sty.primitive.Register.as_dict",
    "ستي_بريميتيف_ريجيستير_اس_ناميدتوبل": "sty.primitive.Register.as_namedtuple",
    "ستي_بريميتيف_ريجيستير_انسخ": "sty.primitive.Register.copy",
    "ستي_بريميتيف_ريجيستير_ضبط_رجب_استدعاء": "sty.primitive.Register.set_rgb_call",
    "ستي_بريميتيف_ريجيستير_ضبط_رينديرفونك": "sty.primitive.Register.set_renderfunc",
    "ستي_بريميتيف_ريجيستير_ضبط_يغتبيت_استدعاء": "sty.primitive.Register.set_eightbit_call",
    "ستي_بريميتيف_ريجيستير_موت": "sty.primitive.Register.mute",
    "ستي_بريميتيف_ريجيستير_ونموت": "sty.primitive.Register.unmute",
    "ستي_بريميتيف_ستيل": "sty.primitive.Style",
    "ستي_ريجيستير_بج_ريجيستير": "sty.register.BgRegister",
    "ستي_ريجيستير_رس_ريجيستير": "sty.register.RsRegister",
    "ستي_ريجيستير_فج_ريجيستير": "sty.register.FgRegister",
    "ستي_ريجيستير_يف_ريجيستير": "sty.register.EfRegister",
    "ستي_رينديرتيب_رجب_بج": "sty.rendertype.RgbBg",
    "ستي_رينديرتيب_رجب_فج": "sty.rendertype.RgbFg",
    "ستي_رينديرتيب_ريندير_نوع": "sty.rendertype.RenderType",
    "ستي_رينديرتيب_سجر": "sty.rendertype.Sgr",
    "ستي_رينديرتيب_يغتبيت_بج": "sty.rendertype.EightbitBg",
    "ستي_رينديرتيب_يغتبيت_فج": "sty.rendertype.EightbitFg",
    "ستي_رينديرفونك_رجب_بج": "sty.renderfunc.rgb_bg",
    "ستي_رينديرفونك_رجب_فج": "sty.renderfunc.rgb_fg",
    "ستي_رينديرفونك_سجر": "sty.renderfunc.sgr",
    "ستي_رينديرفونك_يغتبيت_بج": "sty.renderfunc.eightbit_bg",
    "ستي_رينديرفونك_يغتبيت_فج": "sty.renderfunc.eightbit_fg",
    "ستي_ليب_موت": "sty.lib.mute",
    "ستي_ليب_ونموت": "sty.lib.unmute",
}

STY_CONSTS = {
}

IMPORT_MODULES = ['sty', 'sty.lib', 'sty.primitive', 'sty.register', 'sty.renderfunc', 'sty.rendertype']
IMPORT_CHECK = r"(?<![\w.])(?:sty)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STY_HELP = [
    "# sty - مكتبة sty للغة APL",
]

_STY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sty_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STY_CONSTS:
        return STY_CONSTS[word]
    if word in STY_FUNCS:
        return STY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STY_TOKEN.sub(_sty_replace, text)
