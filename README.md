Last updated: 2026-12-04

# مكتبة esp_pylib للغة APL

مكتبة esp_pylib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `esp_pylib`.

## التثبيت

```
عمار مكتبة تحميل esp_pylib
```

أو من داخل مشروعك:

```apl
استورد esp_pylib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `esp_pylib`، فلازم تكون متسطبة:

```
pip install esp-pylib
```

## الكلمات اللي بتضيفها

**113 عنصراً عربياً** (الدوال: 88، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يسب_بيليب_إعداد_تول_إعداد` | `esp_pylib.config.ToolConfig` | دالة |
| `يسب_بيليب_إعداد_تول_إعداد_جد` | `esp_pylib.config.ToolConfig.find` | دالة |
| `يسب_بيليب_إعداد_تول_إعداد_جلب` | `esp_pylib.config.ToolConfig.get` | دالة |
| `يسب_بيليب_إعداد_تول_إعداد_حمّل` | `esp_pylib.config.ToolConfig.load` | دالة |
| `يسب_بيليب_إعداد_تول_إعداد_ريلود` | `esp_pylib.config.ToolConfig.reload` | دالة |
| `يسب_بيليب_روم_جلب_روم_يلف_دير` | `esp_pylib.rom.get_rom_elf_dir` | دالة |
| `يسب_بيليب_روم_جلب_روم_يلف_مسار` | `esp_pylib.rom.get_rom_elf_path` | دالة |
| `يسب_بيليب_روم_جلب_رومس_جسون_باثس` | `esp_pylib.rom.get_roms_json_paths` | دالة |
| `يسب_بيليب_روم_جلب_يدف_مسار` | `esp_pylib.rom.get_idf_path` | دالة |
| `يسب_بيليب_سيريال_بورتس_بارس_بورت_فيلتيرس` | `esp_pylib.serial_ports.parse_port_filters` | دالة |
| `يسب_بيليب_سيريال_بورتس_جلب_بورت_فيد_بيد` | `esp_pylib.serial_ports.get_port_vid_pid` | دالة |
| `يسب_بيليب_سيريال_بورتس_جلب_بورت_قائمة` | `esp_pylib.serial_ports.get_port_list` | دالة |
| `يسب_بيليب_سيريال_بورتس_جلب_بورت_ناميس` | `esp_pylib.serial_ports.get_port_names` | دالة |
| `يسب_بيليب_سيريال_بورتس_ديتيكت_بورت` | `esp_pylib.serial_ports.detect_port` | دالة |
| `يسب_بيليب_سيريال_ريسيت_بارس_كوستوم_ريسيت_تسلسل` | `esp_pylib.serial_reset.parse_custom_reset_sequence` | دالة |
| `يسب_بيليب_سيريال_ريسيت_ضبط_دتر` | `esp_pylib.serial_reset.set_dtr` | دالة |
| `يسب_بيليب_سيريال_ريسيت_ضبط_دتر_رتس` | `esp_pylib.serial_reset.set_dtr_rts` | دالة |
| `يسب_بيليب_سيريال_ريسيت_ضبط_رتس` | `esp_pylib.serial_reset.set_rts` | دالة |
| `يسب_بيليب_سيريال_ريسيت_كلاسيك_بوتلودير_ريسيت` | `esp_pylib.serial_reset.classic_bootloader_reset` | دالة |
| `يسب_بيليب_سيريال_ريسيت_هارد_ريسيت` | `esp_pylib.serial_reset.hard_reset` | دالة |
| `يسب_بيليب_سيريال_ريسيت_وسب_جتاج_بوتلودير_ريسيت` | `esp_pylib.serial_reset.usb_jtag_bootloader_reset` | دالة |
| `يسب_بيليب_سيريال_ريسيت_وسيس_هاردوار_فلو_كونترول` | `esp_pylib.serial_reset.uses_hardware_flow_control` | دالة |
| `يسب_بيليب_سيريال_ريسيت_ونيكس_تيغت_بوتلودير_ريسيت` | `esp_pylib.serial_reset.unix_tight_bootloader_reset` | دالة |
| `يسب_بيليب_سيريال_ريسيت_يكسيكوت_كوستوم_ريسيت` | `esp_pylib.serial_reset.execute_custom_reset` | دالة |
| `يسب_بيليب_كلي_أنواع_أي_صحيح_نوع` | `esp_pylib.cli_types.AnyIntType` | دالة |
| `يسب_بيليب_كلي_أنواع_أي_صحيح_نوع_كونفيرت` | `esp_pylib.cli_types.AnyIntType.convert` | دالة |
| `يسب_بيليب_كلي_أنواع_ارج_اوتو_صحيح` | `esp_pylib.cli_types.arg_auto_int` | دالة |
| `يسب_بيليب_كلي_أنواع_اوتو_حجم_نوع` | `esp_pylib.cli_types.AutoSizeType` | دالة |
| `يسب_بيليب_كلي_أنواع_اوتو_حجم_نوع_كونفيرت` | `esp_pylib.cli_types.AutoSizeType.convert` | دالة |
| `يسب_بيليب_كلي_أنواع_باود_معدل_نوع` | `esp_pylib.cli_types.BaudRateType` | دالة |
| `يسب_بيليب_كلي_أنواع_باود_معدل_نوع_شيل_كومبليت` | `esp_pylib.cli_types.BaudRateType.shell_complete` | دالة |
| `يسب_بيليب_كلي_أنواع_باود_معدل_نوع_كونفيرت` | `esp_pylib.cli_types.BaudRateType.convert` | دالة |
| `يسب_بيليب_كلي_أنواع_سيريال_بورت_نوع` | `esp_pylib.cli_types.SerialPortType` | دالة |
| `يسب_بيليب_كلي_أنواع_سيريال_بورت_نوع_شيل_كومبليت` | `esp_pylib.cli_types.SerialPortType.shell_complete` | دالة |
| `يسب_بيليب_كلي_أنواع_سيريال_بورت_نوع_كونفيرت` | `esp_pylib.cli_types.SerialPortType.convert` | دالة |
| `يسب_بيليب_كلي_خيارات_خيار_يت_كل` | `esp_pylib.cli_options.OptionEatAll` | دالة |
| `يسب_بيليب_كلي_خيارات_خيار_يت_كل_أضف_إلى_بارسير` | `esp_pylib.cli_options.OptionEatAll.add_to_parser` | دالة |
| `يسب_بيليب_كلي_خيارات_موتوالي_يكسكلوسيف_خيار` | `esp_pylib.cli_options.MutuallyExclusiveOption` | دالة |
| `يسب_بيليب_كلي_خيارات_موتوالي_يكسكلوسيف_خيار_هاندل_بارس_نتيجة` | `esp_pylib.cli_options.MutuallyExclusiveOption.handle_parse_result` | دالة |
| `يسب_بيليب_كلي_خيارات_يسب_ريتش_جمّع` | `esp_pylib.cli_options.EspRichGroup` | دالة |
| `يسب_بيليب_كلي_خيارات_يسب_ريتش_جمّع_بارس_ارجس` | `esp_pylib.cli_options.EspRichGroup.parse_args` | دالة |
| `يسب_بيليب_لوجير_بروجريس_تاسك` | `esp_pylib.logger.ProgressTask` | دالة |
| `يسب_بيليب_لوجير_بروجريس_تاسك_حدّث` | `esp_pylib.logger.ProgressTask.update` | دالة |
| `يسب_بيليب_لوجير_فيربوسيتي` | `esp_pylib.logger.Verbosity` | دالة |
| `يسب_بيليب_لوجير_فيربوسيتي_ميتا` | `esp_pylib.logger.VerbosityMeta` | دالة |
| `يسب_بيليب_لوجير_كاونتير_تاسك` | `esp_pylib.logger.CounterTask` | دالة |
| `يسب_بيليب_لوجير_كاونتير_تاسك_حدّث` | `esp_pylib.logger.CounterTask.update` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل` | `esp_pylib.logger.EspLog` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_أساس` | `esp_pylib.logger.EspLogBase` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_أساس_بروجريس` | `esp_pylib.logger.EspLogBase.progress` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_أساس_بروجريس_بار` | `esp_pylib.logger.EspLogBase.progress_bar` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_أساس_برينت` | `esp_pylib.logger.EspLogBase.print` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_أساس_دي` | `esp_pylib.logger.EspLogBase.die` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_أساس_ديبوج` | `esp_pylib.logger.EspLogBase.debug` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_أساس_ستاج` | `esp_pylib.logger.EspLogBase.stage` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_أساس_ضبط_فيربوسيتي` | `esp_pylib.logger.EspLogBase.set_verbosity` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_أساس_ضبط_معلومات_تدفق` | `esp_pylib.logger.EspLogBase.set_info_stream` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_أساس_كاونتير` | `esp_pylib.logger.EspLogBase.counter` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_أساس_كاونتير_سطر` | `esp_pylib.logger.EspLogBase.counter_line` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_أساس_نوت` | `esp_pylib.logger.EspLogBase.note` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_أساس_هينت` | `esp_pylib.logger.EspLogBase.hint` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_أساس_وارن` | `esp_pylib.logger.EspLogBase.warn` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_أساس_ير` | `esp_pylib.logger.EspLogBase.err` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_بروجريس_بار` | `esp_pylib.logger.EspLog.progress_bar` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_برينت` | `esp_pylib.logger.EspLog.print` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_ديبوج` | `esp_pylib.logger.EspLog.debug` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_ستاج` | `esp_pylib.logger.EspLog.stage` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_ضبط_فيربوسيتي` | `esp_pylib.logger.EspLog.set_verbosity` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_ضبط_كونسول_خيارات` | `esp_pylib.logger.EspLog.set_console_options` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_ضبط_لوجير` | `esp_pylib.logger.EspLog.set_logger` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_ضبط_معلومات_تدفق` | `esp_pylib.logger.EspLog.set_info_stream` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_كاونتير_سطر` | `esp_pylib.logger.EspLog.counter_line` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_نوت` | `esp_pylib.logger.EspLog.note` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_هينت` | `esp_pylib.logger.EspLog.hint` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_وارن` | `esp_pylib.logger.EspLog.warn` | دالة |
| `يسب_بيليب_لوجير_يسب_سجل_ير` | `esp_pylib.logger.EspLog.err` | دالة |
| `يسب_بيليب_وس_أغلق` | `esp_pylib.ws.close` | دالة |
| `يسب_بيليب_وس_انتظار_فور_يفينت` | `esp_pylib.ws.wait_for_event` | دالة |
| `يسب_بيليب_وس_سيند_سجل_ميساج` | `esp_pylib.ws.send_log_message` | دالة |
| `يسب_بيليب_وس_سيند_يفينت` | `esp_pylib.ws.send_event` | دالة |
| `يسب_بيليب_وس_ضبط_وس_ورل` | `esp_pylib.ws.set_ws_url` | دالة |
| `يسب_بيليب_وس_هل_ينابليد` | `esp_pylib.ws.is_enabled` | دالة |
| `يسب_بيليب_وس_ينسور_كونيكتيد` | `esp_pylib.ws.ensure_connected` | دالة |
| `يسب_بيليب_يرورس_إعداد_خطأ` | `esp_pylib.errors.ConfigError` | دالة |
| `يسب_بيليب_يرورس_بورت_فيد_بيد_نوت_فاوند_خطأ` | `esp_pylib.errors.PortVidPidNotFoundError` | دالة |
| `يسب_بيليب_يرورس_فاتال_خطأ` | `esp_pylib.errors.FatalError` | دالة |
| `يسب_بيليب_يرورس_نو_سيريال_بورت_فاوند_خطأ` | `esp_pylib.errors.NoSerialPortFoundError` | دالة |
| `يسب_بيليب_يكسيبثوك_ينستال_استثناء_ريبورتينج` | `esp_pylib.excepthook.install_exception_reporting` | دالة |
| `يسب_بيليب_سيريال_بورتس_TYPE_تشيكينج` | `esp_pylib.serial_ports.TYPE_CHECKING` | ثابت |
| `يسب_بيليب_سيريال_بورتس_يسبريسيف_VID` | `esp_pylib.serial_ports.ESPRESSIF_VID` | ثابت |
| `يسب_بيليب_سيريال_ريسيت_HUPCL` | `esp_pylib.serial_reset.HUPCL` | ثابت |
| `يسب_بيليب_سيريال_ريسيت_PIN_HIGH` | `esp_pylib.serial_reset.PIN_HIGH` | ثابت |
| `يسب_بيليب_سيريال_ريسيت_PIN_LOW` | `esp_pylib.serial_reset.PIN_LOW` | ثابت |
| `يسب_بيليب_سيريال_ريسيت_TIOCM_DTR` | `esp_pylib.serial_reset.TIOCM_DTR` | ثابت |
| `يسب_بيليب_سيريال_ريسيت_TIOCM_RTS` | `esp_pylib.serial_reset.TIOCM_RTS` | ثابت |
| `يسب_بيليب_سيريال_ريسيت_TYPE_تشيكينج` | `esp_pylib.serial_reset.TYPE_CHECKING` | ثابت |
| `يسب_بيليب_سيريال_ريسيت_افتراضي_RESET_DELAY` | `esp_pylib.serial_reset.DEFAULT_RESET_DELAY` | ثابت |
| `يسب_بيليب_سيريال_ريسيت_تيوكمجيت` | `esp_pylib.serial_reset.TIOCMGET` | ثابت |
| `يسب_بيليب_سيريال_ريسيت_تيوكمسيت` | `esp_pylib.serial_reset.TIOCMSET` | ثابت |
| `يسب_بيليب_سيريال_ريسيت_مينيمال_EN_LOW_DELAY` | `esp_pylib.serial_reset.MINIMAL_EN_LOW_DELAY` | ثابت |
| `يسب_بيليب_كلي_أنواع_TYPE_تشيكينج` | `esp_pylib.cli_types.TYPE_CHECKING` | ثابت |
| `يسب_بيليب_كونستانتس_ESP_ROM_BAUD` | `esp_pylib.constants.ESP_ROM_BAUD` | ثابت |
| `يسب_بيليب_كونستانتس_USB_JTAG_سيريال_PID` | `esp_pylib.constants.USB_JTAG_SERIAL_PID` | ثابت |
| `يسب_بيليب_كونستانتس_يسبريسيف_VID` | `esp_pylib.constants.ESPRESSIF_VID` | ثابت |
| `يسب_بيليب_لوجير_ASCII_HALF_بروجريس_CHAR` | `esp_pylib.logger.ASCII_HALF_PROGRESS_CHAR` | ثابت |
| `يسب_بيليب_لوجير_ASCII_بروجريس_CHAR` | `esp_pylib.logger.ASCII_PROGRESS_CHAR` | ثابت |
| `يسب_بيليب_لوجير_TYPE_تشيكينج` | `esp_pylib.logger.TYPE_CHECKING` | ثابت |
| `يسب_بيليب_لوجير_فيربوسيتي_سيلينت` | `esp_pylib.logger.Verbosity.SILENT` | ثابت |
| `يسب_بيليب_لوجير_فيربوسيتي_فيربوس` | `esp_pylib.logger.Verbosity.VERBOSE` | ثابت |
| `يسب_بيليب_لوجير_فيربوسيتي_نورمال` | `esp_pylib.logger.Verbosity.NORMAL` | ثابت |
| `يسب_بيليب_لوجير_ونيكود_HALF_بروجريس_CHAR` | `esp_pylib.logger.UNICODE_HALF_PROGRESS_CHAR` | ثابت |
| `يسب_بيليب_لوجير_ونيكود_بروجريس_CHAR` | `esp_pylib.logger.UNICODE_PROGRESS_CHAR` | ثابت |
| `يسب_بيليب_وس_TYPE_تشيكينج` | `esp_pylib.ws.TYPE_CHECKING` | ثابت |
