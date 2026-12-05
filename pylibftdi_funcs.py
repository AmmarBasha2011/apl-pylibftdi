"""مولّد تلقائياً — مكتبة pylibftdi لـ APL.

مكتبة pylibftdi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pylibftdi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLIBFTDI_FUNCS = {
    "بيليبفتدي_بيتبانج_بيت_بانج_ديفيك": "pylibftdi.bitbang.BitBangDevice",
    "بيليبفتدي_بيتبانج_بيت_بانج_ديفيك_افتح": "pylibftdi.bitbang.BitBangDevice.open",
    "بيليبفتدي_بيتبانج_بيت_بانج_ديفيك_اقرأ_بينس": "pylibftdi.bitbang.BitBangDevice.read_pins",
    "بيليبفتدي_دريفير_دريفير": "pylibftdi.driver.Driver",
    "بيليبفتدي_دريفير_دريفير_قائمة_ديفيسيس": "pylibftdi.driver.Driver.list_devices",
    "بيليبفتدي_دريفير_دريفير_ليبفتدي_فيرسيون": "pylibftdi.driver.Driver.libftdi_version",
    "بيليبفتدي_دريفير_دريفير_ليبوسب_فيرسيون": "pylibftdi.driver.Driver.libusb_version",
    "بيليبفتدي_دريفير_فتدي_ديفيك_قائمة": "pylibftdi.driver.ftdi_device_list",
    "بيليبفتدي_دريفير_فتدي_فيرسيون_معلومات": "pylibftdi.driver.ftdi_version_info",
    "بيليبفتدي_دريفير_ليبفتدي_فيرسيون": "pylibftdi.driver.libftdi_version",
    "بيليبفتدي_دريفير_ليبوسب_فيرسيون": "pylibftdi.driver.libusb_version",
    "بيليبفتدي_دريفير_ليبوسب_فيرسيون_ستروكت": "pylibftdi.driver.libusb_version_struct",
    "بيليبفتدي_ديفيك_ديفيك": "pylibftdi.device.Device",
    "بيليبفتدي_ديفيك_ديفيك_أغلق": "pylibftdi.device.Device.close",
    "بيليبفتدي_ديفيك_ديفيك_افتح": "pylibftdi.device.Device.open",
    "بيليبفتدي_ديفيك_ديفيك_اقرأ": "pylibftdi.device.Device.read",
    "بيليبفتدي_ديفيك_ديفيك_اكتب": "pylibftdi.device.Device.write",
    "بيليبفتدي_ديفيك_ديفيك_التالي": "pylibftdi.device.Device.next",
    "بيليبفتدي_ديفيك_ديفيك_جلب_خطأ_نص": "pylibftdi.device.Device.get_error_string",
    "بيليبفتدي_ديفيك_ديفيك_ريدلين": "pylibftdi.device.Device.readline",
    "بيليبفتدي_ديفيك_ديفيك_ريدلينيس": "pylibftdi.device.Device.readlines",
    "بيليبفتدي_ديفيك_ديفيك_فلوش": "pylibftdi.device.Device.flush",
    "بيليبفتدي_ديفيك_ديفيك_فلوش_اوتبوت": "pylibftdi.device.Device.flush_output",
    "بيليبفتدي_ديفيك_ديفيك_فلوش_ينبوت": "pylibftdi.device.Device.flush_input",
    "بيليبفتدي_ديفيك_ديفيك_هاندل_افتح_خطأ": "pylibftdi.device.Device.handle_open_error",
    "بيليبفتدي_ديفيك_ديفيك_وريتيلينيس": "pylibftdi.device.Device.writelines",
    "بيليبفتدي_ديفيك_فتدي_كونتيكست_بارتيال": "pylibftdi.device.ftdi_context_partial",
    "بيليبفتدي_سيريال_ديفيك_سيريال_ديفيك": "pylibftdi.serial_device.SerialDevice",
    "بيليبفتدي_وتيل_بوس": "pylibftdi.util.Bus",
    "بيليبفتدي_يكسامبليس_بيت_سيرفير_ثريدينج_سيرفير": "pylibftdi.examples.bit_server.ThreadingServer",
    "بيليبفتدي_يكسامبليس_بيت_سيرفير_جلب_باج": "pylibftdi.examples.bit_server.get_page",
    "بيليبفتدي_يكسامبليس_بيت_سيرفير_رونسيرفير": "pylibftdi.examples.bit_server.runserver",
    "بيليبفتدي_يكسامبليس_بيت_سيرفير_ريق_هاندلير": "pylibftdi.examples.bit_server.ReqHandler",
    "بيليبفتدي_يكسامبليس_بيت_سيرفير_ريق_هاندلير_دو_GET": "pylibftdi.examples.bit_server.ReqHandler.do_GET",
    "بيليبفتدي_يكسامبليس_بيت_سيرفير_ريق_هاندلير_دو_POST": "pylibftdi.examples.bit_server.ReqHandler.do_POST",
    "بيليبفتدي_يكسامبليس_بيت_سيرفير_ريق_هاندلير_سيند_رأس": "pylibftdi.examples.bit_server.ReqHandler.send_head",
    "بيليبفتدي_يكسامبليس_بين_اقرأ_جلب_قيمة": "pylibftdi.examples.pin_read.get_value",
    "بيليبفتدي_يكسامبليس_بين_اقرأ_ديسبلي_قيمة": "pylibftdi.examples.pin_read.display_value",
    "بيليبفتدي_يكسامبليس_بين_اقرأ_ديسبلي_لوب": "pylibftdi.examples.pin_read.display_loop",
    "بيليبفتدي_يكسامبليس_بين_اقرأ_مين": "pylibftdi.examples.pin_read.main",
    "بيليبفتدي_يكسامبليس_سيريال_ترانسفير_تيست_رس": "pylibftdi.examples.serial_transfer.test_rs",
    "بيليبفتدي_يكسامبليس_سيريال_ترانسفير_تيست_فول_دوبليكس_ترانسفير": "pylibftdi.examples.serial_transfer.test_full_duplex_transfer",
    "بيليبفتدي_يكسامبليس_سيريال_ترانسفير_تيست_هالف_دوبليكس_ترانسفير": "pylibftdi.examples.serial_transfer.test_half_duplex_transfer",
    "بيليبفتدي_يكسامبليس_سيريال_ترانسفير_عشوائي_تدفق": "pylibftdi.examples.serial_transfer.RandomStream",
    "بيليبفتدي_يكسامبليس_سيريال_ترانسفير_عشوائي_تدفق_تشيكسوم": "pylibftdi.examples.serial_transfer.RandomStream.checksum",
    "بيليبفتدي_يكسامبليس_سيريال_ترانسفير_عشوائي_تدفق_ريسيت": "pylibftdi.examples.serial_transfer.RandomStream.reset",
    "بيليبفتدي_يكسامبليس_سيريال_ترانسفير_مين": "pylibftdi.examples.serial_transfer.main",
    "بيليبفتدي_يكسامبليس_سيريال_ترانسفير_هالف_دوبليكس_ترانسفير": "pylibftdi.examples.serial_transfer.HalfDuplexTransfer",
    "بيليبفتدي_يكسامبليس_سيريال_ترانسفير_هالف_دوبليكس_ترانسفير_اربط": "pylibftdi.examples.serial_transfer.HalfDuplexTransfer.join",
    "بيليبفتدي_يكسامبليس_سيريال_ترانسفير_هالف_دوبليكس_ترانسفير_جو": "pylibftdi.examples.serial_transfer.HalfDuplexTransfer.go",
    "بيليبفتدي_يكسامبليس_سيريال_ترانسفير_هالف_دوبليكس_ترانسفير_ريدير": "pylibftdi.examples.serial_transfer.HalfDuplexTransfer.reader",
    "بيليبفتدي_يكسامبليس_سيريال_ترانسفير_هالف_دوبليكس_ترانسفير_ريسولتس": "pylibftdi.examples.serial_transfer.HalfDuplexTransfer.results",
    "بيليبفتدي_يكسامبليس_سيريال_ترانسفير_هالف_دوبليكس_ترانسفير_وريتير": "pylibftdi.examples.serial_transfer.HalfDuplexTransfer.writer",
    "بيليبفتدي_يكسامبليس_سيريال_لوباك_تيست_نص": "pylibftdi.examples.serial_loopback.test_string",
    "بيليبفتدي_يكسامبليس_سيريال_لوباك_لوباك_تيستير": "pylibftdi.examples.serial_loopback.LoopbackTester",
    "بيليبفتدي_يكسامبليس_سيريال_لوباك_لوباك_تيستير_تنصيف": "pylibftdi.examples.serial_loopback.LoopbackTester.bisect",
    "بيليبفتدي_يكسامبليس_سيريال_لوباك_لوباك_تيستير_تيست_تكرار": "pylibftdi.examples.serial_loopback.LoopbackTester.test_iter",
    "بيليبفتدي_يكسامبليس_سيريال_لوباك_لوباك_تيستير_تيست_لوباك": "pylibftdi.examples.serial_loopback.LoopbackTester.test_loopback",
    "بيليبفتدي_يكسامبليس_سيريال_لوباك_لوباك_تيستير_مين": "pylibftdi.examples.serial_loopback.LoopbackTester.main",
    "بيليبفتدي_يكسامبليس_قائمة_ديفيسيس_جلب_فتدي_ديفيك_قائمة": "pylibftdi.examples.list_devices.get_ftdi_device_list",
    "بيليبفتدي_يكسامبليس_قائمة_ديفيسيس_مين": "pylibftdi.examples.list_devices.main",
    "بيليبفتدي_يكسامبليس_لكد_LCD": "pylibftdi.examples.lcd.LCD",
    "بيليبفتدي_يكسامبليس_لكد_LCD_اكتب_بيانات": "pylibftdi.examples.lcd.LCD.write_data",
    "بيليبفتدي_يكسامبليس_لكد_LCD_اكتب_كمد": "pylibftdi.examples.lcd.LCD.write_cmd",
    "بيليبفتدي_يكسامبليس_لكد_LCD_ينيت_فاور_بيت": "pylibftdi.examples.lcd.LCD.init_four_bit",
    "بيليبفتدي_يكسامبليس_لكد_ديسبلي": "pylibftdi.examples.lcd.display",
    "بيليبفتدي_يكسامبليس_ليد_فلاش_فلاش_فوريفير": "pylibftdi.examples.led_flash.flash_forever",
    "بيليبفتدي_يكسامبليس_ليد_فلاش_مين": "pylibftdi.examples.led_flash.main",
    "بيليبفتدي_يكسامبليس_ماجيك_كاندل_كاندل": "pylibftdi.examples.magic_candle.Candle",
    "بيليبفتدي_يكسامبليس_ماجيك_كاندل_كاندل_شغّل": "pylibftdi.examples.magic_candle.Candle.run",
    "بيليبفتدي_يكسامبليس_معلومات_فتدي_معلومات": "pylibftdi.examples.info.ftdi_info",
    "بيليبفتدي_يكسامبليس_مورس_اوتبوت": "pylibftdi.examples.morse.output",
    "بيليبفتدي_يكسامبليس_مورس_مين": "pylibftdi.examples.morse.main",
    "بيليبفتدي_يكسامبليس_ميدي_اوتبوت_سكال": "pylibftdi.examples.midi_output.scale",
    "بيليبفتدي_يكسامبليس_ميدي_اوتبوت_فولوم": "pylibftdi.examples.midi_output.volume",
    "بيليبفتدي_يكسامبليس_ميدي_اوتبوت_ميدي_ديفيك": "pylibftdi.examples.midi_output.MidiDevice",
}

PYLIBFTDI_CONSTS = {
    "بيليبفتدي_ALL_اوتبوتس": "pylibftdi.ALL_OUTPUTS",
    "بيليبفتدي_ALL_ينبوتس": "pylibftdi.ALL_INPUTS",
    "بيليبفتدي_BB_INPUT": "pylibftdi.BB_INPUT",
    "بيليبفتدي_BB_اوتبوت": "pylibftdi.BB_OUTPUT",
    "بيليبفتدي_FLUSH_BOTH": "pylibftdi.FLUSH_BOTH",
    "بيليبفتدي_FLUSH_INPUT": "pylibftdi.FLUSH_INPUT",
    "بيليبفتدي_FLUSH_اوتبوت": "pylibftdi.FLUSH_OUTPUT",
    "بيليبفتدي_بيتبانج_ALL_اوتبوتس": "pylibftdi.bitbang.ALL_OUTPUTS",
    "بيليبفتدي_بيتبانج_ALL_ينبوتس": "pylibftdi.bitbang.ALL_INPUTS",
    "بيليبفتدي_بيتبانج_BB_INPUT": "pylibftdi.bitbang.BB_INPUT",
    "بيليبفتدي_بيتبانج_BB_اوتبوت": "pylibftdi.bitbang.BB_OUTPUT",
    "بيليبفتدي_بيتبانج_بيتمود_بيتبانج": "pylibftdi.bitbang.BITMODE_BITBANG",
    "بيليبفتدي_دريفير_FLUSH_BOTH": "pylibftdi.driver.FLUSH_BOTH",
    "بيليبفتدي_دريفير_FLUSH_INPUT": "pylibftdi.driver.FLUSH_INPUT",
    "بيليبفتدي_دريفير_FLUSH_اوتبوت": "pylibftdi.driver.FLUSH_OUTPUT",
    "بيليبفتدي_دريفير_FTDI_ERROR_ديفيك_NOT_FOUND": "pylibftdi.driver.FTDI_ERROR_DEVICE_NOT_FOUND",
    "بيليبفتدي_دريفير_FTDI_فيندور_ID": "pylibftdi.driver.FTDI_VENDOR_ID",
    "بيليبفتدي_دريفير_بيتمود_RESET": "pylibftdi.driver.BITMODE_RESET",
    "بيليبفتدي_دريفير_بيتمود_بيتبانج": "pylibftdi.driver.BITMODE_BITBANG",
    "بيليبفتدي_ديفيك_ERR_HELP_CLAIM_FAIL": "pylibftdi.device.ERR_HELP_CLAIM_FAIL",
    "بيليبفتدي_ديفيك_ERR_HELP_LINUX_CLAIM_FAIL": "pylibftdi.device.ERR_HELP_LINUX_CLAIM_FAIL",
    "بيليبفتدي_ديفيك_ERR_HELP_LINUX_OPEN_FAIL": "pylibftdi.device.ERR_HELP_LINUX_OPEN_FAIL",
    "بيليبفتدي_ديفيك_ERR_HELP_MACOS_CLAIM_FAIL": "pylibftdi.device.ERR_HELP_MACOS_CLAIM_FAIL",
    "بيليبفتدي_ديفيك_ERR_HELP_NOT_FOUND_FAIL": "pylibftdi.device.ERR_HELP_NOT_FOUND_FAIL",
    "بيليبفتدي_ديفيك_FLUSH_BOTH": "pylibftdi.device.FLUSH_BOTH",
    "بيليبفتدي_ديفيك_FLUSH_INPUT": "pylibftdi.device.FLUSH_INPUT",
    "بيليبفتدي_ديفيك_FLUSH_اوتبوت": "pylibftdi.device.FLUSH_OUTPUT",
    "بيليبفتدي_ديفيك_FTDI_ERROR_ديفيك_NOT_FOUND": "pylibftdi.device.FTDI_ERROR_DEVICE_NOT_FOUND",
    "بيليبفتدي_ديفيك_بيتمود_RESET": "pylibftdi.device.BITMODE_RESET",
    "بيليبفتدي_سيريال_ديفيك_CTS_MASK": "pylibftdi.serial_device.CTS_MASK",
    "بيليبفتدي_سيريال_ديفيك_DSR_MASK": "pylibftdi.serial_device.DSR_MASK",
    "بيليبفتدي_سيريال_ديفيك_RI_MASK": "pylibftdi.serial_device.RI_MASK",
    "بيليبفتدي_يكسامبليس_بيت_سيرفير_HTTP_PORT": "pylibftdi.examples.bit_server.HTTP_PORT",
    "بيليبفتدي_يكسامبليس_بين_اقرأ_ALL_ينبوتس": "pylibftdi.examples.pin_read.ALL_INPUTS",
    "بيليبفتدي_يكسامبليس_ميدي_اوتبوت_START_NOTE": "pylibftdi.examples.midi_output.START_NOTE",
    "بيليبفتدي_ينتيرفاك_A": "pylibftdi.INTERFACE_A",
    "بيليبفتدي_ينتيرفاك_ANY": "pylibftdi.INTERFACE_ANY",
    "بيليبفتدي_ينتيرفاك_B": "pylibftdi.INTERFACE_B",
    "بيليبفتدي_ينتيرفاك_C": "pylibftdi.INTERFACE_C",
    "بيليبفتدي_ينتيرفاك_D": "pylibftdi.INTERFACE_D",
}

IMPORT_MODULES = ['pylibftdi', 'pylibftdi.bitbang', 'pylibftdi.device', 'pylibftdi.driver', 'pylibftdi.examples.bit_server', 'pylibftdi.examples.info', 'pylibftdi.examples.lcd', 'pylibftdi.examples.led_flash', 'pylibftdi.examples.list_devices', 'pylibftdi.examples.magic_candle', 'pylibftdi.examples.midi_output', 'pylibftdi.examples.morse', 'pylibftdi.examples.pin_read', 'pylibftdi.examples.serial_loopback', 'pylibftdi.examples.serial_transfer', 'pylibftdi.serial_device', 'pylibftdi.util']
IMPORT_CHECK = r"(?<![\w.])(?:pylibftdi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLIBFTDI_HELP = [
    "# pylibftdi - مكتبة pylibftdi للغة APL",
]

_PYLIBFTDI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pylibftdi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLIBFTDI_CONSTS:
        return PYLIBFTDI_CONSTS[word]
    if word in PYLIBFTDI_FUNCS:
        return PYLIBFTDI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLIBFTDI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLIBFTDI_TOKEN.sub(_pylibftdi_replace, text)
