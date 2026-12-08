"""مولّد تلقائياً — مكتبة tanish_graph لـ APL.

مكتبة holograph للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية holograph، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TANISH_GRAPH_FUNCS = {
    "هولوجراف_تشارتس_بار_دراو_بار": "holograph.charts.bar.draw_bar",
    "هولوجراف_تشارتس_سطر_دراو_سطر": "holograph.charts.line.draw_line",
    "هولوجراف_ثيم_جلب_ثيم": "holograph.theme.get_theme",
    "هولوجراف_كلي_بارس_قيم": "holograph.cli.parse_values",
    "هولوجراف_كلي_ريندير_جراف": "holograph.cli.render_graph",
    "هولوجراف_كلي_مين": "holograph.cli.main",
    "هولوجراف_كور_جلب_تيرمينال_حجم": "holograph.core.get_terminal_size",
    "هولوجراف_كور_سكال_قيم": "holograph.core.scale_values",
    "هولوجراف_كور_كولوريز": "holograph.core.colorize",
}

TANISH_GRAPH_CONSTS = {
}

IMPORT_MODULES = ['holograph', 'holograph.charts.bar', 'holograph.charts.line', 'holograph.cli', 'holograph.core', 'holograph.theme']
IMPORT_CHECK = r"(?<![\w.])(?:holograph)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TANISH_GRAPH_HELP = [
    "# tanish_graph - مكتبة holograph للغة APL",
]

_TANISH_GRAPH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tanish_graph_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TANISH_GRAPH_CONSTS:
        return TANISH_GRAPH_CONSTS[word]
    if word in TANISH_GRAPH_FUNCS:
        return TANISH_GRAPH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TANISH_GRAPH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TANISH_GRAPH_TOKEN.sub(_tanish_graph_replace, text)
