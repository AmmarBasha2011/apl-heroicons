"""مولّد تلقائياً — مكتبة heroicons لـ APL.

مكتبة heroicons للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية heroicons، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HEROICONS_FUNCS = {
    "هيرويكونس_جينجا_هيرويكون_اوتلين": "heroicons.jinja.heroicon_outline",
    "هيرويكونس_جينجا_هيرويكون_سوليد": "heroicons.jinja.heroicon_solid",
    "هيرويكونس_جينجا_هيرويكون_ميكرو": "heroicons.jinja.heroicon_micro",
    "هيرويكونس_جينجا_هيرويكون_ميني": "heroicons.jinja.heroicon_mini",
    "هيرويكونس_كلي_جينجا_ريبلاك": "heroicons.cli.jinja_replace",
    "هيرويكونس_كلي_حدّث_فيليس": "heroicons.cli.update_files",
    "هيرويكونس_كلي_دجانجو_ريبلاك": "heroicons.cli.django_replace",
    "هيرويكونس_كلي_مين": "heroicons.cli.main",
    "هيرويكونس_يكون_دويس_نوت_يكسيست": "heroicons.IconDoesNotExist",
}

HEROICONS_CONSTS = {
}

IMPORT_MODULES = ['heroicons', 'heroicons.cli', 'heroicons.jinja']
IMPORT_CHECK = r"(?<![\w.])(?:heroicons)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HEROICONS_HELP = [
    "# heroicons - مكتبة heroicons للغة APL",
]

_HEROICONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _heroicons_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HEROICONS_CONSTS:
        return HEROICONS_CONSTS[word]
    if word in HEROICONS_FUNCS:
        return HEROICONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HEROICONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HEROICONS_TOKEN.sub(_heroicons_replace, text)
