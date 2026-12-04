"""مولّد تلقائياً — مكتبة esp_pylib لـ APL.

مكتبة esp_pylib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية esp_pylib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ESP_PYLIB_FUNCS = {
    "يسب_بيليب_إعداد_تول_إعداد": "esp_pylib.config.ToolConfig",
    "يسب_بيليب_إعداد_تول_إعداد_جد": "esp_pylib.config.ToolConfig.find",
    "يسب_بيليب_إعداد_تول_إعداد_جلب": "esp_pylib.config.ToolConfig.get",
    "يسب_بيليب_إعداد_تول_إعداد_حمّل": "esp_pylib.config.ToolConfig.load",
    "يسب_بيليب_إعداد_تول_إعداد_ريلود": "esp_pylib.config.ToolConfig.reload",
    "يسب_بيليب_روم_جلب_روم_يلف_دير": "esp_pylib.rom.get_rom_elf_dir",
    "يسب_بيليب_روم_جلب_روم_يلف_مسار": "esp_pylib.rom.get_rom_elf_path",
    "يسب_بيليب_روم_جلب_رومس_جسون_باثس": "esp_pylib.rom.get_roms_json_paths",
    "يسب_بيليب_روم_جلب_يدف_مسار": "esp_pylib.rom.get_idf_path",
    "يسب_بيليب_سيريال_بورتس_بارس_بورت_فيلتيرس": "esp_pylib.serial_ports.parse_port_filters",
    "يسب_بيليب_سيريال_بورتس_جلب_بورت_فيد_بيد": "esp_pylib.serial_ports.get_port_vid_pid",
    "يسب_بيليب_سيريال_بورتس_جلب_بورت_قائمة": "esp_pylib.serial_ports.get_port_list",
    "يسب_بيليب_سيريال_بورتس_جلب_بورت_ناميس": "esp_pylib.serial_ports.get_port_names",
    "يسب_بيليب_سيريال_بورتس_ديتيكت_بورت": "esp_pylib.serial_ports.detect_port",
    "يسب_بيليب_سيريال_ريسيت_بارس_كوستوم_ريسيت_تسلسل": "esp_pylib.serial_reset.parse_custom_reset_sequence",
    "يسب_بيليب_سيريال_ريسيت_ضبط_دتر": "esp_pylib.serial_reset.set_dtr",
    "يسب_بيليب_سيريال_ريسيت_ضبط_دتر_رتس": "esp_pylib.serial_reset.set_dtr_rts",
    "يسب_بيليب_سيريال_ريسيت_ضبط_رتس": "esp_pylib.serial_reset.set_rts",
    "يسب_بيليب_سيريال_ريسيت_كلاسيك_بوتلودير_ريسيت": "esp_pylib.serial_reset.classic_bootloader_reset",
    "يسب_بيليب_سيريال_ريسيت_هارد_ريسيت": "esp_pylib.serial_reset.hard_reset",
    "يسب_بيليب_سيريال_ريسيت_وسب_جتاج_بوتلودير_ريسيت": "esp_pylib.serial_reset.usb_jtag_bootloader_reset",
    "يسب_بيليب_سيريال_ريسيت_وسيس_هاردوار_فلو_كونترول": "esp_pylib.serial_reset.uses_hardware_flow_control",
    "يسب_بيليب_سيريال_ريسيت_ونيكس_تيغت_بوتلودير_ريسيت": "esp_pylib.serial_reset.unix_tight_bootloader_reset",
    "يسب_بيليب_سيريال_ريسيت_يكسيكوت_كوستوم_ريسيت": "esp_pylib.serial_reset.execute_custom_reset",
    "يسب_بيليب_كلي_أنواع_أي_صحيح_نوع": "esp_pylib.cli_types.AnyIntType",
    "يسب_بيليب_كلي_أنواع_أي_صحيح_نوع_كونفيرت": "esp_pylib.cli_types.AnyIntType.convert",
    "يسب_بيليب_كلي_أنواع_ارج_اوتو_صحيح": "esp_pylib.cli_types.arg_auto_int",
    "يسب_بيليب_كلي_أنواع_اوتو_حجم_نوع": "esp_pylib.cli_types.AutoSizeType",
    "يسب_بيليب_كلي_أنواع_اوتو_حجم_نوع_كونفيرت": "esp_pylib.cli_types.AutoSizeType.convert",
    "يسب_بيليب_كلي_أنواع_باود_معدل_نوع": "esp_pylib.cli_types.BaudRateType",
    "يسب_بيليب_كلي_أنواع_باود_معدل_نوع_شيل_كومبليت": "esp_pylib.cli_types.BaudRateType.shell_complete",
    "يسب_بيليب_كلي_أنواع_باود_معدل_نوع_كونفيرت": "esp_pylib.cli_types.BaudRateType.convert",
    "يسب_بيليب_كلي_أنواع_سيريال_بورت_نوع": "esp_pylib.cli_types.SerialPortType",
    "يسب_بيليب_كلي_أنواع_سيريال_بورت_نوع_شيل_كومبليت": "esp_pylib.cli_types.SerialPortType.shell_complete",
    "يسب_بيليب_كلي_أنواع_سيريال_بورت_نوع_كونفيرت": "esp_pylib.cli_types.SerialPortType.convert",
    "يسب_بيليب_كلي_خيارات_خيار_يت_كل": "esp_pylib.cli_options.OptionEatAll",
    "يسب_بيليب_كلي_خيارات_خيار_يت_كل_أضف_إلى_بارسير": "esp_pylib.cli_options.OptionEatAll.add_to_parser",
    "يسب_بيليب_كلي_خيارات_موتوالي_يكسكلوسيف_خيار": "esp_pylib.cli_options.MutuallyExclusiveOption",
    "يسب_بيليب_كلي_خيارات_موتوالي_يكسكلوسيف_خيار_هاندل_بارس_نتيجة": "esp_pylib.cli_options.MutuallyExclusiveOption.handle_parse_result",
    "يسب_بيليب_كلي_خيارات_يسب_ريتش_جمّع": "esp_pylib.cli_options.EspRichGroup",
    "يسب_بيليب_كلي_خيارات_يسب_ريتش_جمّع_بارس_ارجس": "esp_pylib.cli_options.EspRichGroup.parse_args",
    "يسب_بيليب_لوجير_بروجريس_تاسك": "esp_pylib.logger.ProgressTask",
    "يسب_بيليب_لوجير_بروجريس_تاسك_حدّث": "esp_pylib.logger.ProgressTask.update",
    "يسب_بيليب_لوجير_فيربوسيتي": "esp_pylib.logger.Verbosity",
    "يسب_بيليب_لوجير_فيربوسيتي_ميتا": "esp_pylib.logger.VerbosityMeta",
    "يسب_بيليب_لوجير_كاونتير_تاسك": "esp_pylib.logger.CounterTask",
    "يسب_بيليب_لوجير_كاونتير_تاسك_حدّث": "esp_pylib.logger.CounterTask.update",
    "يسب_بيليب_لوجير_يسب_سجل": "esp_pylib.logger.EspLog",
    "يسب_بيليب_لوجير_يسب_سجل_أساس": "esp_pylib.logger.EspLogBase",
    "يسب_بيليب_لوجير_يسب_سجل_أساس_بروجريس": "esp_pylib.logger.EspLogBase.progress",
    "يسب_بيليب_لوجير_يسب_سجل_أساس_بروجريس_بار": "esp_pylib.logger.EspLogBase.progress_bar",
    "يسب_بيليب_لوجير_يسب_سجل_أساس_برينت": "esp_pylib.logger.EspLogBase.print",
    "يسب_بيليب_لوجير_يسب_سجل_أساس_دي": "esp_pylib.logger.EspLogBase.die",
    "يسب_بيليب_لوجير_يسب_سجل_أساس_ديبوج": "esp_pylib.logger.EspLogBase.debug",
    "يسب_بيليب_لوجير_يسب_سجل_أساس_ستاج": "esp_pylib.logger.EspLogBase.stage",
    "يسب_بيليب_لوجير_يسب_سجل_أساس_ضبط_فيربوسيتي": "esp_pylib.logger.EspLogBase.set_verbosity",
    "يسب_بيليب_لوجير_يسب_سجل_أساس_ضبط_معلومات_تدفق": "esp_pylib.logger.EspLogBase.set_info_stream",
    "يسب_بيليب_لوجير_يسب_سجل_أساس_كاونتير": "esp_pylib.logger.EspLogBase.counter",
    "يسب_بيليب_لوجير_يسب_سجل_أساس_كاونتير_سطر": "esp_pylib.logger.EspLogBase.counter_line",
    "يسب_بيليب_لوجير_يسب_سجل_أساس_نوت": "esp_pylib.logger.EspLogBase.note",
    "يسب_بيليب_لوجير_يسب_سجل_أساس_هينت": "esp_pylib.logger.EspLogBase.hint",
    "يسب_بيليب_لوجير_يسب_سجل_أساس_وارن": "esp_pylib.logger.EspLogBase.warn",
    "يسب_بيليب_لوجير_يسب_سجل_أساس_ير": "esp_pylib.logger.EspLogBase.err",
    "يسب_بيليب_لوجير_يسب_سجل_بروجريس_بار": "esp_pylib.logger.EspLog.progress_bar",
    "يسب_بيليب_لوجير_يسب_سجل_برينت": "esp_pylib.logger.EspLog.print",
    "يسب_بيليب_لوجير_يسب_سجل_ديبوج": "esp_pylib.logger.EspLog.debug",
    "يسب_بيليب_لوجير_يسب_سجل_ستاج": "esp_pylib.logger.EspLog.stage",
    "يسب_بيليب_لوجير_يسب_سجل_ضبط_فيربوسيتي": "esp_pylib.logger.EspLog.set_verbosity",
    "يسب_بيليب_لوجير_يسب_سجل_ضبط_كونسول_خيارات": "esp_pylib.logger.EspLog.set_console_options",
    "يسب_بيليب_لوجير_يسب_سجل_ضبط_لوجير": "esp_pylib.logger.EspLog.set_logger",
    "يسب_بيليب_لوجير_يسب_سجل_ضبط_معلومات_تدفق": "esp_pylib.logger.EspLog.set_info_stream",
    "يسب_بيليب_لوجير_يسب_سجل_كاونتير_سطر": "esp_pylib.logger.EspLog.counter_line",
    "يسب_بيليب_لوجير_يسب_سجل_نوت": "esp_pylib.logger.EspLog.note",
    "يسب_بيليب_لوجير_يسب_سجل_هينت": "esp_pylib.logger.EspLog.hint",
    "يسب_بيليب_لوجير_يسب_سجل_وارن": "esp_pylib.logger.EspLog.warn",
    "يسب_بيليب_لوجير_يسب_سجل_ير": "esp_pylib.logger.EspLog.err",
    "يسب_بيليب_وس_أغلق": "esp_pylib.ws.close",
    "يسب_بيليب_وس_انتظار_فور_يفينت": "esp_pylib.ws.wait_for_event",
    "يسب_بيليب_وس_سيند_سجل_ميساج": "esp_pylib.ws.send_log_message",
    "يسب_بيليب_وس_سيند_يفينت": "esp_pylib.ws.send_event",
    "يسب_بيليب_وس_ضبط_وس_ورل": "esp_pylib.ws.set_ws_url",
    "يسب_بيليب_وس_هل_ينابليد": "esp_pylib.ws.is_enabled",
    "يسب_بيليب_وس_ينسور_كونيكتيد": "esp_pylib.ws.ensure_connected",
    "يسب_بيليب_يرورس_إعداد_خطأ": "esp_pylib.errors.ConfigError",
    "يسب_بيليب_يرورس_بورت_فيد_بيد_نوت_فاوند_خطأ": "esp_pylib.errors.PortVidPidNotFoundError",
    "يسب_بيليب_يرورس_فاتال_خطأ": "esp_pylib.errors.FatalError",
    "يسب_بيليب_يرورس_نو_سيريال_بورت_فاوند_خطأ": "esp_pylib.errors.NoSerialPortFoundError",
    "يسب_بيليب_يكسيبثوك_ينستال_استثناء_ريبورتينج": "esp_pylib.excepthook.install_exception_reporting",
}

ESP_PYLIB_CONSTS = {
    "يسب_بيليب_سيريال_بورتس_TYPE_تشيكينج": "esp_pylib.serial_ports.TYPE_CHECKING",
    "يسب_بيليب_سيريال_بورتس_يسبريسيف_VID": "esp_pylib.serial_ports.ESPRESSIF_VID",
    "يسب_بيليب_سيريال_ريسيت_HUPCL": "esp_pylib.serial_reset.HUPCL",
    "يسب_بيليب_سيريال_ريسيت_PIN_HIGH": "esp_pylib.serial_reset.PIN_HIGH",
    "يسب_بيليب_سيريال_ريسيت_PIN_LOW": "esp_pylib.serial_reset.PIN_LOW",
    "يسب_بيليب_سيريال_ريسيت_TIOCM_DTR": "esp_pylib.serial_reset.TIOCM_DTR",
    "يسب_بيليب_سيريال_ريسيت_TIOCM_RTS": "esp_pylib.serial_reset.TIOCM_RTS",
    "يسب_بيليب_سيريال_ريسيت_TYPE_تشيكينج": "esp_pylib.serial_reset.TYPE_CHECKING",
    "يسب_بيليب_سيريال_ريسيت_افتراضي_RESET_DELAY": "esp_pylib.serial_reset.DEFAULT_RESET_DELAY",
    "يسب_بيليب_سيريال_ريسيت_تيوكمجيت": "esp_pylib.serial_reset.TIOCMGET",
    "يسب_بيليب_سيريال_ريسيت_تيوكمسيت": "esp_pylib.serial_reset.TIOCMSET",
    "يسب_بيليب_سيريال_ريسيت_مينيمال_EN_LOW_DELAY": "esp_pylib.serial_reset.MINIMAL_EN_LOW_DELAY",
    "يسب_بيليب_كلي_أنواع_TYPE_تشيكينج": "esp_pylib.cli_types.TYPE_CHECKING",
    "يسب_بيليب_كونستانتس_ESP_ROM_BAUD": "esp_pylib.constants.ESP_ROM_BAUD",
    "يسب_بيليب_كونستانتس_USB_JTAG_سيريال_PID": "esp_pylib.constants.USB_JTAG_SERIAL_PID",
    "يسب_بيليب_كونستانتس_يسبريسيف_VID": "esp_pylib.constants.ESPRESSIF_VID",
    "يسب_بيليب_لوجير_ASCII_HALF_بروجريس_CHAR": "esp_pylib.logger.ASCII_HALF_PROGRESS_CHAR",
    "يسب_بيليب_لوجير_ASCII_بروجريس_CHAR": "esp_pylib.logger.ASCII_PROGRESS_CHAR",
    "يسب_بيليب_لوجير_TYPE_تشيكينج": "esp_pylib.logger.TYPE_CHECKING",
    "يسب_بيليب_لوجير_فيربوسيتي_سيلينت": "esp_pylib.logger.Verbosity.SILENT",
    "يسب_بيليب_لوجير_فيربوسيتي_فيربوس": "esp_pylib.logger.Verbosity.VERBOSE",
    "يسب_بيليب_لوجير_فيربوسيتي_نورمال": "esp_pylib.logger.Verbosity.NORMAL",
    "يسب_بيليب_لوجير_ونيكود_HALF_بروجريس_CHAR": "esp_pylib.logger.UNICODE_HALF_PROGRESS_CHAR",
    "يسب_بيليب_لوجير_ونيكود_بروجريس_CHAR": "esp_pylib.logger.UNICODE_PROGRESS_CHAR",
    "يسب_بيليب_وس_TYPE_تشيكينج": "esp_pylib.ws.TYPE_CHECKING",
}

IMPORT_MODULES = ['esp_pylib', 'esp_pylib.cli_options', 'esp_pylib.cli_types', 'esp_pylib.config', 'esp_pylib.constants', 'esp_pylib.errors', 'esp_pylib.excepthook', 'esp_pylib.logger', 'esp_pylib.rom', 'esp_pylib.serial_ports', 'esp_pylib.serial_reset', 'esp_pylib.ws']
IMPORT_CHECK = r"(?<![\w.])(?:esp_pylib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ESP_PYLIB_HELP = [
    "# esp_pylib - مكتبة esp_pylib للغة APL",
]

_ESP_PYLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _esp_pylib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ESP_PYLIB_CONSTS:
        return ESP_PYLIB_CONSTS[word]
    if word in ESP_PYLIB_FUNCS:
        return ESP_PYLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ESP_PYLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ESP_PYLIB_TOKEN.sub(_esp_pylib_replace, text)
