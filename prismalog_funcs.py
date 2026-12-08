"""مولّد تلقائياً — مكتبة prismalog لـ APL.

مكتبة prismalog للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prismalog، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PRISMALOG_FUNCS = {
    "بريسمالوج_إعداد_تسجيل_إعداد": "prismalog.config.LoggingConfig",
    "بريسمالوج_إعداد_تسجيل_إعداد_بارس_كلي_ارجس": "prismalog.config.LoggingConfig.parse_cli_args",
    "بريسمالوج_إعداد_تسجيل_إعداد_جلب": "prismalog.config.LoggingConfig.get",
    "بريسمالوج_إعداد_تسجيل_إعداد_جلب_إعداد": "prismalog.config.LoggingConfig.get_config",
    "بريسمالوج_إعداد_تسجيل_إعداد_جلب_فيلينام_بريفيكس": "prismalog.config.LoggingConfig.get_filename_prefix",
    "بريسمالوج_إعداد_تسجيل_إعداد_جلب_ليفيل": "prismalog.config.LoggingConfig.get_level",
    "بريسمالوج_إعداد_تسجيل_إعداد_حمّل_فروم_ملف": "prismalog.config.LoggingConfig.load_from_file",
    "بريسمالوج_إعداد_تسجيل_إعداد_حمّل_فروم_ينف": "prismalog.config.LoggingConfig.load_from_env",
    "بريسمالوج_إعداد_تسجيل_إعداد_ديبوج_برينت": "prismalog.config.LoggingConfig.debug_print",
    "بريسمالوج_إعداد_تسجيل_إعداد_ريسيت": "prismalog.config.LoggingConfig.reset",
    "بريسمالوج_إعداد_تسجيل_إعداد_ضبط": "prismalog.config.LoggingConfig.set",
    "بريسمالوج_إعداد_تسجيل_إعداد_طبّق_ليفيل": "prismalog.config.LoggingConfig.map_level",
    "بريسمالوج_إعداد_تسجيل_إعداد_هل_ينيتياليزيد": "prismalog.config.LoggingConfig.is_initialized",
    "بريسمالوج_إعداد_تسجيل_إعداد_ينيتياليز": "prismalog.config.LoggingConfig.initialize",
    "بريسمالوج_ارجبارسير_أضف_تسجيل_ارجومينتس": "prismalog.argparser.add_logging_arguments",
    "بريسمالوج_ارجبارسير_تسجيل_ارجومينت_بارسير": "prismalog.argparser.LoggingArgumentParser",
    "بريسمالوج_ارجبارسير_تسجيل_ارجومينت_بارسير_أضف_ارجومينتس": "prismalog.argparser.LoggingArgumentParser.add_arguments",
    "بريسمالوج_ارجبارسير_تسجيل_ارجومينت_بارسير_إنشاء_بارسير": "prismalog.argparser.LoggingArgumentParser.create_parser",
    "بريسمالوج_ارجبارسير_تسجيل_ارجومينت_بارسير_يكستراكت_تسجيل_ارجس": "prismalog.argparser.LoggingArgumentParser.extract_logging_args",
    "بريسمالوج_ارجبارسير_جلب_ارجومينت_بارسير": "prismalog.argparser.get_argument_parser",
    "بريسمالوج_ارجبارسير_يكستراكت_تسجيل_ارجس": "prismalog.argparser.extract_logging_args",
    "بريسمالوج_سجل_إنشاء_لوجير": "prismalog.log.create_logger",
    "بريسمالوج_سجل_جلب_كالير_فرام": "prismalog.log.get_caller_frame",
    "بريسمالوج_سجل_جلب_كلاس_لوجير": "prismalog.log.get_class_logger",
    "بريسمالوج_سجل_جلب_لوجير": "prismalog.log.get_logger",
    "بريسمالوج_سجل_جلب_مودول_اسم": "prismalog.log.get_module_name",
    "بريسمالوج_سجل_ريجيستير_استثناء_هوك": "prismalog.log.register_exception_hook",
    "بريسمالوج_سجل_سجل_إلى_ملف": "prismalog.log.log_to_file",
    "بريسمالوج_سجل_كريتيكال_يكسيت_هاندلير": "prismalog.log.CriticalExitHandler",
    "بريسمالوج_سجل_كريتيكال_يكسيت_هاندلير_ديسابل_يكسيت": "prismalog.log.CriticalExitHandler.disable_exit",
    "بريسمالوج_سجل_كريتيكال_يكسيت_هاندلير_يميت": "prismalog.log.CriticalExitHandler.emit",
    "بريسمالوج_سجل_كريتيكال_يكسيت_هاندلير_ينابل_يكسيت": "prismalog.log.CriticalExitHandler.enable_exit",
    "بريسمالوج_سجل_كولوريد_فورماتير": "prismalog.log.ColoredFormatter",
    "بريسمالوج_سجل_كولوريد_فورماتير_فورمات": "prismalog.log.ColoredFormatter.format",
    "بريسمالوج_سجل_كولوريد_فورماتير_فورمات_وقت": "prismalog.log.ColoredFormatter.formatTime",
    "بريسمالوج_سجل_كولوريد_لوجير": "prismalog.log.ColoredLogger",
    "بريسمالوج_سجل_كولوريد_لوجير_استثناء": "prismalog.log.ColoredLogger.exception",
    "بريسمالوج_سجل_كولوريد_لوجير_حدّث_لوجير_ليفيل": "prismalog.log.ColoredLogger.update_logger_level",
    "بريسمالوج_سجل_كولوريد_لوجير_خطأ": "prismalog.log.ColoredLogger.error",
    "بريسمالوج_سجل_كولوريد_لوجير_ديبوج": "prismalog.log.ColoredLogger.debug",
    "بريسمالوج_سجل_كولوريد_لوجير_ريسيت": "prismalog.log.ColoredLogger.reset",
    "بريسمالوج_سجل_كولوريد_لوجير_سيتوب_ملف_هاندلير": "prismalog.log.ColoredLogger.setup_file_handler",
    "بريسمالوج_سجل_كولوريد_لوجير_كريتيكال": "prismalog.log.ColoredLogger.critical",
    "بريسمالوج_سجل_كولوريد_لوجير_معلومات": "prismalog.log.ColoredLogger.info",
    "بريسمالوج_سجل_كولوريد_لوجير_وارنينج": "prismalog.log.ColoredLogger.warning",
    "بريسمالوج_سجل_كونفيجور_يكستيرنال_لوجيرس": "prismalog.log.configure_external_loggers",
    "بريسمالوج_سجل_مولتي_بروسيسينج_سجل": "prismalog.log.MultiProcessingLog",
    "بريسمالوج_سجل_مولتي_بروسيسينج_سجل_أغلق": "prismalog.log.MultiProcessingLog.close",
    "بريسمالوج_سجل_مولتي_بروسيسينج_سجل_دو_رولوفير": "prismalog.log.MultiProcessingLog.doRollover",
    "بريسمالوج_سجل_مولتي_بروسيسينج_سجل_ضبط_فورماتير": "prismalog.log.MultiProcessingLog.setFormatter",
    "بريسمالوج_سجل_مولتي_بروسيسينج_سجل_يميت": "prismalog.log.MultiProcessingLog.emit",
    "بريسمالوج_سجل_هاندل_كريتيكال_استثناء": "prismalog.log.handle_critical_exception",
    "بريسمالوج_سجل_ينابل_ديبوج_تسجيل": "prismalog.log.enable_debug_logging",
    "بريسمالوج_سجل_ينيت_روت_لوجير": "prismalog.log.init_root_logger",
    "بريسمالوج_سيتوب_تسجيل": "prismalog.setup_logging",
}

PRISMALOG_CONSTS = {
    "بريسمالوج_سجل_كولوريد_فورماتير_RESET": "prismalog.log.ColoredFormatter.RESET",
}

IMPORT_MODULES = ['prismalog', 'prismalog.argparser', 'prismalog.config', 'prismalog.log']
IMPORT_CHECK = r"(?<![\w.])(?:prismalog)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PRISMALOG_HELP = [
    "# prismalog - مكتبة prismalog للغة APL",
]

_PRISMALOG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prismalog_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PRISMALOG_CONSTS:
        return PRISMALOG_CONSTS[word]
    if word in PRISMALOG_FUNCS:
        return PRISMALOG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PRISMALOG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PRISMALOG_TOKEN.sub(_prismalog_replace, text)
