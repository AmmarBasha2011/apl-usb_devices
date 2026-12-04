"""مولّد تلقائياً — مكتبة usb_devices لـ APL.

مكتبة usb_devices للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية usb_devices، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

USB_DEVICES_FUNCS = {
    "وسب_ديفيسيس_USB_ديفيك": "usb_devices.USBDevice",
    "وسب_ديفيسيس_USB_ديفيك_اسينك_ريسيت": "usb_devices.USBDevice.async_reset",
    "وسب_ديفيسيس_USB_ديفيك_اسينك_سيتوب": "usb_devices.USBDevice.async_setup",
    "وسب_ديفيسيس_USB_ديفيك_ريسيت": "usb_devices.USBDevice.reset",
    "وسب_ديفيسيس_USB_ديفيك_سيتوب": "usb_devices.USBDevice.setup",
    "وسب_ديفيسيس_بلويتوث_ديفيك": "usb_devices.BluetoothDevice",
    "وسب_ديفيسيس_بلويتوث_ديفيك_اسينك_ريسيت": "usb_devices.BluetoothDevice.async_reset",
    "وسب_ديفيسيس_بلويتوث_ديفيك_اسينك_سيتوب": "usb_devices.BluetoothDevice.async_setup",
    "وسب_ديفيسيس_بلويتوث_ديفيك_ريسيت": "usb_devices.BluetoothDevice.reset",
    "وسب_ديفيسيس_بلويتوث_ديفيك_سيتوب": "usb_devices.BluetoothDevice.setup",
    "وسب_ديفيسيس_نوت_AUSB_ديفيك_خطأ": "usb_devices.NotAUSBDeviceError",
}

USB_DEVICES_CONSTS = {
    "وسب_ديفيسيس_وسبديفس_RESET": "usb_devices.USBDEVFS_RESET",
}

IMPORT_MODULES = ['usb_devices']
IMPORT_CHECK = r"(?<![\w.])(?:usb_devices)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

USB_DEVICES_HELP = [
    "# usb_devices - مكتبة usb_devices للغة APL",
]

_USB_DEVICES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _usb_devices_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in USB_DEVICES_CONSTS:
        return USB_DEVICES_CONSTS[word]
    if word in USB_DEVICES_FUNCS:
        return USB_DEVICES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def USB_DEVICES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _USB_DEVICES_TOKEN.sub(_usb_devices_replace, text)
