"""مولّد تلقائياً — مكتبة flexbuild لـ APL.

مكتبة flexbuild للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flexbuild، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLEXBUILD_FUNCS = {
    "فليكسبويلد_بروجيكت_إنشاء_ميتاداتا": "flexbuild.project.create_metadata",
    "فليكسبويلد_بروجيكت_إنشاء_ينتريبوينتس": "flexbuild.project.create_entrypoints",
    "فليكسبويلد_بروجيكت_اقرأ_بروجيكت": "flexbuild.project.read_project",
    "فليكسبويلد_بروجيكت_بروجيكت": "flexbuild.project.Project",
    "فليكسبويلد_بروجيكت_جد_روت": "flexbuild.project.find_root",
    "فليكسبويلد_بروجيكت_فاليدات_اسم": "flexbuild.project.validate_name",
    "فليكسبويلد_بروجيكت_فورمات_بيوبل": "flexbuild.project.format_people",
    "فليكسبويلد_هيلبيرس_جد_فيليس": "flexbuild.helpers.find_files",
    "فليكسبويلد_هيلبيرس_سكان_فولدير": "flexbuild.helpers.scan_folder",
    "فليكسبويلد_هيلبيرس_شغّل_كوماند": "flexbuild.helpers.run_command",
    "فليكسبويلد_هيلبيرس_فورمات_مفتاح_قيمة": "flexbuild.helpers.format_key_value",
    "فليكسبويلد_هيلبيرس_ميرج_ديكتس": "flexbuild.helpers.merge_dicts",
    "فليكسبويلد_وهيل_وهيل": "flexbuild.wheel.Wheel",
    "فليكسبويلد_وهيل_وهيل_أضف": "flexbuild.wheel.Wheel.add",
}

FLEXBUILD_CONSTS = {
}

IMPORT_MODULES = ['flexbuild', 'flexbuild.build_editable', 'flexbuild.build_sdist', 'flexbuild.build_wheel', 'flexbuild.helpers', 'flexbuild.project', 'flexbuild.wheel']
IMPORT_CHECK = r"(?<![\w.])(?:flexbuild)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLEXBUILD_HELP = [
    "# flexbuild - مكتبة flexbuild للغة APL",
]

_FLEXBUILD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flexbuild_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLEXBUILD_CONSTS:
        return FLEXBUILD_CONSTS[word]
    if word in FLEXBUILD_FUNCS:
        return FLEXBUILD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLEXBUILD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLEXBUILD_TOKEN.sub(_flexbuild_replace, text)
