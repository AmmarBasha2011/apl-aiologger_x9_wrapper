"""مولّد تلقائياً — مكتبة aiologger_x9_wrapper لـ APL.

مكتبة aiologger_x9_wrapper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiologger_x9_wrapper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOLOGGER_X9_WRAPPER_FUNCS = {
    "يولوجير_كس_9_غلاف_دتو_فورماتير_DTO": "aiologger_x9_wrapper.dto.FormatterDTO",
    "يولوجير_كس_9_غلاف_دتو_فولدير_هاندلير_DTO": "aiologger_x9_wrapper.dto.FolderHandlerDTO",
    "يولوجير_كس_9_غلاف_فورماتيرس_سجل_فورماتير": "aiologger_x9_wrapper.formatters.LogFormatter",
    "يولوجير_كس_9_غلاف_فورماتيرس_سجل_فورماتير_بويلد_فورمات": "aiologger_x9_wrapper.formatters.LogFormatter.build_format",
    "يولوجير_كس_9_غلاف_لوجير_شوتدون_لوجيرس": "aiologger_x9_wrapper.logger.shutdown_loggers",
    "يولوجير_كس_9_غلاف_لوجير_لوجير": "aiologger_x9_wrapper.logger.Logger",
    "يولوجير_كس_9_غلاف_لوجير_لوجير_اكتب_سجل": "aiologger_x9_wrapper.logger.Logger.write_log",
    "يولوجير_كس_9_غلاف_هاندليرس_فولدير_هاندلير": "aiologger_x9_wrapper.handlers.FolderHandler",
    "يولوجير_كس_9_غلاف_هاندليرس_فولدير_هاندلير_بويلد_فورمات": "aiologger_x9_wrapper.handlers.FolderHandler.build_format",
    "يولوجير_كس_9_غلاف_ينومس_سجل_فورماتس": "aiologger_x9_wrapper.enums.LogFormats",
    "يولوجير_كس_9_غلاف_ينومس_ليفيلس": "aiologger_x9_wrapper.enums.Levels",
}

AIOLOGGER_X9_WRAPPER_CONSTS = {
    "يولوجير_كس_9_غلاف_لوجير_DEBUG": "aiologger_x9_wrapper.logger.DEBUG",
}

IMPORT_MODULES = ['aiologger_x9_wrapper', 'aiologger_x9_wrapper.dto', 'aiologger_x9_wrapper.enums', 'aiologger_x9_wrapper.formatters', 'aiologger_x9_wrapper.handlers', 'aiologger_x9_wrapper.logger']
IMPORT_CHECK = r"(?<![\w.])(?:aiologger_x9_wrapper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOLOGGER_X9_WRAPPER_HELP = [
    "# aiologger_x9_wrapper - مكتبة aiologger_x9_wrapper للغة APL",
]

_AIOLOGGER_X9_WRAPPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiologger_x9_wrapper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOLOGGER_X9_WRAPPER_CONSTS:
        return AIOLOGGER_X9_WRAPPER_CONSTS[word]
    if word in AIOLOGGER_X9_WRAPPER_FUNCS:
        return AIOLOGGER_X9_WRAPPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOLOGGER_X9_WRAPPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOLOGGER_X9_WRAPPER_TOKEN.sub(_aiologger_x9_wrapper_replace, text)
