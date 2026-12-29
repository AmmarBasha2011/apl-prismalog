Last updated: 2026-12-08

# مكتبة prismalog للغة APL

مكتبة prismalog للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `prismalog`.

## التثبيت

```
عمار مكتبة تحميل prismalog
```

أو من داخل مشروعك:

```apl
استورد prismalog
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `prismalog`، فلازم تكون متسطبة:

```
pip install prismalog
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 55، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بريسمالوج_إعداد_تسجيل_إعداد` | `prismalog.config.LoggingConfig` | دالة |
| `بريسمالوج_إعداد_تسجيل_إعداد_بارس_كلي_ارجس` | `prismalog.config.LoggingConfig.parse_cli_args` | دالة |
| `بريسمالوج_إعداد_تسجيل_إعداد_جلب` | `prismalog.config.LoggingConfig.get` | دالة |
| `بريسمالوج_إعداد_تسجيل_إعداد_جلب_إعداد` | `prismalog.config.LoggingConfig.get_config` | دالة |
| `بريسمالوج_إعداد_تسجيل_إعداد_جلب_فيلينام_بريفيكس` | `prismalog.config.LoggingConfig.get_filename_prefix` | دالة |
| `بريسمالوج_إعداد_تسجيل_إعداد_جلب_ليفيل` | `prismalog.config.LoggingConfig.get_level` | دالة |
| `بريسمالوج_إعداد_تسجيل_إعداد_حمّل_فروم_ملف` | `prismalog.config.LoggingConfig.load_from_file` | دالة |
| `بريسمالوج_إعداد_تسجيل_إعداد_حمّل_فروم_ينف` | `prismalog.config.LoggingConfig.load_from_env` | دالة |
| `بريسمالوج_إعداد_تسجيل_إعداد_ديبوج_برينت` | `prismalog.config.LoggingConfig.debug_print` | دالة |
| `بريسمالوج_إعداد_تسجيل_إعداد_ريسيت` | `prismalog.config.LoggingConfig.reset` | دالة |
| `بريسمالوج_إعداد_تسجيل_إعداد_ضبط` | `prismalog.config.LoggingConfig.set` | دالة |
| `بريسمالوج_إعداد_تسجيل_إعداد_طبّق_ليفيل` | `prismalog.config.LoggingConfig.map_level` | دالة |
| `بريسمالوج_إعداد_تسجيل_إعداد_هل_ينيتياليزيد` | `prismalog.config.LoggingConfig.is_initialized` | دالة |
| `بريسمالوج_إعداد_تسجيل_إعداد_ينيتياليز` | `prismalog.config.LoggingConfig.initialize` | دالة |
| `بريسمالوج_ارجبارسير_أضف_تسجيل_ارجومينتس` | `prismalog.argparser.add_logging_arguments` | دالة |
| `بريسمالوج_ارجبارسير_تسجيل_ارجومينت_بارسير` | `prismalog.argparser.LoggingArgumentParser` | دالة |
| `بريسمالوج_ارجبارسير_تسجيل_ارجومينت_بارسير_أضف_ارجومينتس` | `prismalog.argparser.LoggingArgumentParser.add_arguments` | دالة |
| `بريسمالوج_ارجبارسير_تسجيل_ارجومينت_بارسير_إنشاء_بارسير` | `prismalog.argparser.LoggingArgumentParser.create_parser` | دالة |
| `بريسمالوج_ارجبارسير_تسجيل_ارجومينت_بارسير_يكستراكت_تسجيل_ارجس` | `prismalog.argparser.LoggingArgumentParser.extract_logging_args` | دالة |
| `بريسمالوج_ارجبارسير_جلب_ارجومينت_بارسير` | `prismalog.argparser.get_argument_parser` | دالة |
| `بريسمالوج_ارجبارسير_يكستراكت_تسجيل_ارجس` | `prismalog.argparser.extract_logging_args` | دالة |
| `بريسمالوج_سجل_إنشاء_لوجير` | `prismalog.log.create_logger` | دالة |
| `بريسمالوج_سجل_جلب_كالير_فرام` | `prismalog.log.get_caller_frame` | دالة |
| `بريسمالوج_سجل_جلب_كلاس_لوجير` | `prismalog.log.get_class_logger` | دالة |
| `بريسمالوج_سجل_جلب_لوجير` | `prismalog.log.get_logger` | دالة |
| `بريسمالوج_سجل_جلب_مودول_اسم` | `prismalog.log.get_module_name` | دالة |
| `بريسمالوج_سجل_ريجيستير_استثناء_هوك` | `prismalog.log.register_exception_hook` | دالة |
| `بريسمالوج_سجل_سجل_إلى_ملف` | `prismalog.log.log_to_file` | دالة |
| `بريسمالوج_سجل_كريتيكال_يكسيت_هاندلير` | `prismalog.log.CriticalExitHandler` | دالة |
| `بريسمالوج_سجل_كريتيكال_يكسيت_هاندلير_ديسابل_يكسيت` | `prismalog.log.CriticalExitHandler.disable_exit` | دالة |
| `بريسمالوج_سجل_كريتيكال_يكسيت_هاندلير_يميت` | `prismalog.log.CriticalExitHandler.emit` | دالة |
| `بريسمالوج_سجل_كريتيكال_يكسيت_هاندلير_ينابل_يكسيت` | `prismalog.log.CriticalExitHandler.enable_exit` | دالة |
| `بريسمالوج_سجل_كولوريد_فورماتير` | `prismalog.log.ColoredFormatter` | دالة |
| `بريسمالوج_سجل_كولوريد_فورماتير_فورمات` | `prismalog.log.ColoredFormatter.format` | دالة |
| `بريسمالوج_سجل_كولوريد_فورماتير_فورمات_وقت` | `prismalog.log.ColoredFormatter.formatTime` | دالة |
| `بريسمالوج_سجل_كولوريد_لوجير` | `prismalog.log.ColoredLogger` | دالة |
| `بريسمالوج_سجل_كولوريد_لوجير_استثناء` | `prismalog.log.ColoredLogger.exception` | دالة |
| `بريسمالوج_سجل_كولوريد_لوجير_حدّث_لوجير_ليفيل` | `prismalog.log.ColoredLogger.update_logger_level` | دالة |
| `بريسمالوج_سجل_كولوريد_لوجير_خطأ` | `prismalog.log.ColoredLogger.error` | دالة |
| `بريسمالوج_سجل_كولوريد_لوجير_ديبوج` | `prismalog.log.ColoredLogger.debug` | دالة |
| `بريسمالوج_سجل_كولوريد_لوجير_ريسيت` | `prismalog.log.ColoredLogger.reset` | دالة |
| `بريسمالوج_سجل_كولوريد_لوجير_سيتوب_ملف_هاندلير` | `prismalog.log.ColoredLogger.setup_file_handler` | دالة |
| `بريسمالوج_سجل_كولوريد_لوجير_كريتيكال` | `prismalog.log.ColoredLogger.critical` | دالة |
| `بريسمالوج_سجل_كولوريد_لوجير_معلومات` | `prismalog.log.ColoredLogger.info` | دالة |
| `بريسمالوج_سجل_كولوريد_لوجير_وارنينج` | `prismalog.log.ColoredLogger.warning` | دالة |
| `بريسمالوج_سجل_كونفيجور_يكستيرنال_لوجيرس` | `prismalog.log.configure_external_loggers` | دالة |
| `بريسمالوج_سجل_مولتي_بروسيسينج_سجل` | `prismalog.log.MultiProcessingLog` | دالة |
| `بريسمالوج_سجل_مولتي_بروسيسينج_سجل_أغلق` | `prismalog.log.MultiProcessingLog.close` | دالة |
| `بريسمالوج_سجل_مولتي_بروسيسينج_سجل_دو_رولوفير` | `prismalog.log.MultiProcessingLog.doRollover` | دالة |
| `بريسمالوج_سجل_مولتي_بروسيسينج_سجل_ضبط_فورماتير` | `prismalog.log.MultiProcessingLog.setFormatter` | دالة |
| `بريسمالوج_سجل_مولتي_بروسيسينج_سجل_يميت` | `prismalog.log.MultiProcessingLog.emit` | دالة |
| `بريسمالوج_سجل_هاندل_كريتيكال_استثناء` | `prismalog.log.handle_critical_exception` | دالة |
| `بريسمالوج_سجل_ينابل_ديبوج_تسجيل` | `prismalog.log.enable_debug_logging` | دالة |
| `بريسمالوج_سجل_ينيت_روت_لوجير` | `prismalog.log.init_root_logger` | دالة |
| `بريسمالوج_سيتوب_تسجيل` | `prismalog.setup_logging` | دالة |
| `بريسمالوج_سجل_كولوريد_فورماتير_RESET` | `prismalog.log.ColoredFormatter.RESET` | ثابت |
