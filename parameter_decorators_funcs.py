"""مولّد تلقائياً — مكتبة parameter_decorators لـ APL.

مكتبة parameter_decorators للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية parameter_decorators، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PARAMETER_DECORATORS_FUNCS = {
    "باراميتير_ديكوراتورس_ديكوراتورس_مسار_إلى_نص_مسار_إلى_نص": "parameter_decorators.decorators.path_to_str.PathToStr",
    "باراميتير_ديكوراتورس_ديكوراتورس_مسار_إلى_نص_مسار_إلى_نص_2": "parameter_decorators.decorators.path_to_str.path_to_str",
    "باراميتير_ديكوراتورس_ديكوراتورس_مسار_إلى_نص_مسار_إلى_نص_رينوتات": "parameter_decorators.decorators.path_to_str.PathToStr.reannotate",
    "باراميتير_ديكوراتورس_ديكوراتورس_مسار_إلى_نص_مسار_إلى_نص_رينوتاتيون_فاليدات": "parameter_decorators.decorators.path_to_str.PathToStr.reannotation_validate",
    "باراميتير_ديكوراتورس_ديكوراتورس_مسار_إلى_نص_مسار_إلى_نص_فاليدات": "parameter_decorators.decorators.path_to_str.PathToStr.validate",
    "باراميتير_ديكوراتورس_ديكوراتورس_مسار_إلى_نص_مسار_إلى_نص_كونفيرت": "parameter_decorators.decorators.path_to_str.PathToStr.convert",
    "باراميتير_ديكوراتورس_ديكوراتورس_نص_إلى_مسار_نص_إلى_مسار": "parameter_decorators.decorators.str_to_path.StrToPath",
    "باراميتير_ديكوراتورس_ديكوراتورس_نص_إلى_مسار_نص_إلى_مسار_2": "parameter_decorators.decorators.str_to_path.str_to_path",
    "باراميتير_ديكوراتورس_ديكوراتورس_نص_إلى_مسار_نص_إلى_مسار_رينوتات": "parameter_decorators.decorators.str_to_path.StrToPath.reannotate",
    "باراميتير_ديكوراتورس_ديكوراتورس_نص_إلى_مسار_نص_إلى_مسار_رينوتاتيون_فاليدات": "parameter_decorators.decorators.str_to_path.StrToPath.reannotation_validate",
    "باراميتير_ديكوراتورس_ديكوراتورس_نص_إلى_مسار_نص_إلى_مسار_فاليدات": "parameter_decorators.decorators.str_to_path.StrToPath.validate",
    "باراميتير_ديكوراتورس_ديكوراتورس_نص_إلى_مسار_نص_إلى_مسار_كونفيرت": "parameter_decorators.decorators.str_to_path.StrToPath.convert",
    "باراميتير_ديكوراتورس_ديكوراتيون_ينتيرفاك_ديكوراتيون_ينتيرفاك": "parameter_decorators.decoration_interface.DecorationInterface",
    "باراميتير_ديكوراتورس_ديكوراتيون_ينتيرفاك_ديكوراتيون_ينتيرفاك_رينوتات": "parameter_decorators.decoration_interface.DecorationInterface.reannotate",
    "باراميتير_ديكوراتورس_ديكوراتيون_ينتيرفاك_ديكوراتيون_ينتيرفاك_رينوتاتيون_فاليدات": "parameter_decorators.decoration_interface.DecorationInterface.reannotation_validate",
    "باراميتير_ديكوراتورس_ديكوراتيون_ينتيرفاك_ديكوراتيون_ينتيرفاك_فاليدات": "parameter_decorators.decoration_interface.DecorationInterface.validate",
    "باراميتير_ديكوراتورس_ديكوراتيون_ينتيرفاك_ديكوراتيون_ينتيرفاك_كونفيرت": "parameter_decorators.decoration_interface.DecorationInterface.convert",
    "باراميتير_ديكوراتورس_كومون_إنشاء_مزخرف": "parameter_decorators.common.create_decorator",
}

PARAMETER_DECORATORS_CONSTS = {
}

IMPORT_MODULES = ['parameter_decorators', 'parameter_decorators.common', 'parameter_decorators.decoration_interface', 'parameter_decorators.decorators.path_to_str', 'parameter_decorators.decorators.str_to_path']
IMPORT_CHECK = r"(?<![\w.])(?:parameter_decorators)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PARAMETER_DECORATORS_HELP = [
    "# parameter_decorators - مكتبة parameter_decorators للغة APL",
]

_PARAMETER_DECORATORS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _parameter_decorators_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PARAMETER_DECORATORS_CONSTS:
        return PARAMETER_DECORATORS_CONSTS[word]
    if word in PARAMETER_DECORATORS_FUNCS:
        return PARAMETER_DECORATORS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PARAMETER_DECORATORS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PARAMETER_DECORATORS_TOKEN.sub(_parameter_decorators_replace, text)
