"""مولّد تلقائياً — مكتبة json_minify لـ APL.

مكتبة json_minify للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية json_minify، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSON_MINIFY_FUNCS = {
    "جسون_مينيفي_تيست_جسون_مينيفي_جسون_مينيفي_تيست_كاس": "json_minify.test_json_minify.JsonMinifyTestCase",
    "جسون_مينيفي_تيست_جسون_مينيفي_جسون_مينيفي_تيست_كاس_تيست_1": "json_minify.test_json_minify.JsonMinifyTestCase.test_1",
    "جسون_مينيفي_تيست_جسون_مينيفي_جسون_مينيفي_تيست_كاس_تيست_2": "json_minify.test_json_minify.JsonMinifyTestCase.test_2",
    "جسون_مينيفي_تيست_جسون_مينيفي_جسون_مينيفي_تيست_كاس_تيست_3": "json_minify.test_json_minify.JsonMinifyTestCase.test_3",
    "جسون_مينيفي_تيست_جسون_مينيفي_جسون_مينيفي_تيست_كاس_تيست_4": "json_minify.test_json_minify.JsonMinifyTestCase.test_4",
    "جسون_مينيفي_تيست_جسون_مينيفي_جسون_مينيفي_تيست_كاس_تيمبلات": "json_minify.test_json_minify.JsonMinifyTestCase.template",
    "جسون_مينيفي_جسون_مينيفي": "json_minify.json_minify",
}

JSON_MINIFY_CONSTS = {
}

IMPORT_MODULES = ['json_minify', 'json_minify.test_json_minify']
IMPORT_CHECK = r"(?<![\w.])(?:json_minify)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSON_MINIFY_HELP = [
    "# json_minify - مكتبة json_minify للغة APL",
]

_JSON_MINIFY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _json_minify_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSON_MINIFY_CONSTS:
        return JSON_MINIFY_CONSTS[word]
    if word in JSON_MINIFY_FUNCS:
        return JSON_MINIFY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSON_MINIFY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSON_MINIFY_TOKEN.sub(_json_minify_replace, text)
