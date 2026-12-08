"""مولّد تلقائياً — مكتبة leeco لـ APL.

مكتبة leeco للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية leeco، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LEECO_FUNCS = {
    "ليكو_بيانات_ستروكتوريس_تري_نود": "leeco.data_structures.TreeNode",
    "ليكو_بيانات_ستروكتوريس_قائمة_نود": "leeco.data_structures.ListNode",
    "ليكو_تيست": "leeco.test",
    "ليكو_ستروكتس_تيست_كاس": "leeco.structs.TestCase",
    "ليكو_ستروكتس_نتيجة": "leeco.structs.Result",
    "ليكو_ستروكتس_نتيجة_راو": "leeco.structs.Result.raw",
    "ليكو_ستروكتس_نتيجة_فورماتيد": "leeco.structs.Result.formatted",
    "ليكو_ينجيكت": "leeco.inject",
}

LEECO_CONSTS = {
}

IMPORT_MODULES = ['leeco', 'leeco.data_structures', 'leeco.structs']
IMPORT_CHECK = r"(?<![\w.])(?:leeco)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LEECO_HELP = [
    "# leeco - مكتبة leeco للغة APL",
]

_LEECO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _leeco_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LEECO_CONSTS:
        return LEECO_CONSTS[word]
    if word in LEECO_FUNCS:
        return LEECO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LEECO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LEECO_TOKEN.sub(_leeco_replace, text)
