"""مولّد تلقائياً — مكتبة mypy_gitlab_code_quality لـ APL.

مكتبة mypy_gitlab_code_quality للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mypy_gitlab_code_quality، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MYPY_GITLAB_CODE_QUALITY_FUNCS = {
    "ميبي_جيتلاب_كود_كواليتي_ألحق_ور_مدّد": "mypy_gitlab_code_quality.append_or_extend",
    "ميبي_جيتلاب_كود_كواليتي_بارس_يسوي": "mypy_gitlab_code_quality.parse_issue",
    "ميبي_جيتلاب_كود_كواليتي_جيتلاب_يسوي": "mypy_gitlab_code_quality.GitlabIssue",
    "ميبي_جيتلاب_كود_كواليتي_جيتلاب_يسوي_أسطر": "mypy_gitlab_code_quality.GitlabIssueLines",
    "ميبي_جيتلاب_كود_كواليتي_جيتلاب_يسوي_لوكاتيون": "mypy_gitlab_code_quality.GitlabIssueLocation",
    "ميبي_جيتلاب_كود_كواليتي_جينيرات_ريبورت": "mypy_gitlab_code_quality.generate_report",
    "ميبي_جيتلاب_كود_كواليتي_سيفيريتي": "mypy_gitlab_code_quality.Severity",
    "ميبي_جيتلاب_كود_كواليتي_مين": "mypy_gitlab_code_quality.main",
}

MYPY_GITLAB_CODE_QUALITY_CONSTS = {
    "ميبي_جيتلاب_كود_كواليتي_TYPE_تشيكينج": "mypy_gitlab_code_quality.TYPE_CHECKING",
}

IMPORT_MODULES = ['mypy_gitlab_code_quality']
IMPORT_CHECK = r"(?<![\w.])(?:mypy_gitlab_code_quality)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MYPY_GITLAB_CODE_QUALITY_HELP = [
    "# mypy_gitlab_code_quality - مكتبة mypy_gitlab_code_quality للغة APL",
]

_MYPY_GITLAB_CODE_QUALITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mypy_gitlab_code_quality_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MYPY_GITLAB_CODE_QUALITY_CONSTS:
        return MYPY_GITLAB_CODE_QUALITY_CONSTS[word]
    if word in MYPY_GITLAB_CODE_QUALITY_FUNCS:
        return MYPY_GITLAB_CODE_QUALITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MYPY_GITLAB_CODE_QUALITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MYPY_GITLAB_CODE_QUALITY_TOKEN.sub(_mypy_gitlab_code_quality_replace, text)
