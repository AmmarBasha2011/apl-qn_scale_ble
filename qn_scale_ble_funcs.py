"""مولّد تلقائياً — مكتبة qn_scale_ble لـ APL.

مكتبة qn_scale_ble للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qn_scale_ble، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QN_SCALE_BLE_FUNCS = {
    "قن_سكال_بل_بارسير_بارس": "qn_scale_ble.parser.parse",
    "قن_سكال_بل_بارسير_سكال_بيانات": "qn_scale_ble.parser.ScaleData",
    "قن_سكال_بل_بارسير_قن_سكال": "qn_scale_ble.parser.QnScale",
    "قن_سكال_بل_بارسير_قن_سكال_اسينك_إيقاف": "qn_scale_ble.parser.QnScale.async_stop",
    "قن_سكال_بل_بارسير_قن_سكال_اسينك_بدء": "qn_scale_ble.parser.QnScale.async_start",
    "قن_سكال_بل_بارسير_ويغت_ونيت": "qn_scale_ble.parser.WeightUnit",
    "قن_سكال_بل_بلويتوث_إنشاء_ادف_ريسيفير": "qn_scale_ble.bluetooth.create_adv_receiver",
    "قن_سكال_بل_بلويتوث_ادفيرتيسيمينت_ريسيفير": "qn_scale_ble.bluetooth.AdvertisementReceiver",
    "قن_سكال_بل_بلويتوث_ادفيرتيسيمينت_ريسيفير_إيقاف": "qn_scale_ble.bluetooth.AdvertisementReceiver.stop",
    "قن_سكال_بل_بلويتوث_ادفيرتيسيمينت_ريسيفير_بدء": "qn_scale_ble.bluetooth.AdvertisementReceiver.start",
    "قن_سكال_بل_بلويتوث_ادفيرتيسيمينت_ريسيفير_ضبط_ادف_رد_نداء": "qn_scale_ble.bluetooth.AdvertisementReceiver.set_adv_callback",
    "قن_سكال_بل_بلويتوث_ادفيرتيسيمينت_ريسيفير_ونسيت_ادف_رد_نداء": "qn_scale_ble.bluetooth.AdvertisementReceiver.unset_adv_callback",
    "قن_سكال_بل_بلويتوث_بلويتوث_سكانينج_نمط": "qn_scale_ble.bluetooth.BluetoothScanningMode",
    "قن_سكال_بل_بلويتوث_مجموع_تشيكسوم": "qn_scale_ble.bluetooth.sum_checksum",
    "قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس": "qn_scale_ble.body_metrics.BodyMetrics",
    "قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_باسال_ميتابوليك_معدل": "qn_scale_ble.body_metrics.BodyMetrics.basal_metabolic_rate",
    "قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_بروتين_بيرسينتاج": "qn_scale_ble.body_metrics.BodyMetrics.protein_percentage",
    "قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_بمي_سكور": "qn_scale_ble.body_metrics.BodyMetrics.bmi_score",
    "قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_بودي_فات_بيرسينتاج": "qn_scale_ble.body_metrics.BodyMetrics.body_fat_percentage",
    "قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_بودي_ماس_فهرس": "qn_scale_ble.body_metrics.BodyMetrics.body_mass_index",
    "قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_بودي_واتير_بيرسينتاج": "qn_scale_ble.body_metrics.BodyMetrics.body_water_percentage",
    "قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_بون_ماس": "qn_scale_ble.body_metrics.BodyMetrics.bone_mass",
    "قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_سكيليتال_موسكل_بيرسينتاج": "qn_scale_ble.body_metrics.BodyMetrics.skeletal_muscle_percentage",
    "قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_سوبكوتانياوس_فات_بيرسينتاج": "qn_scale_ble.body_metrics.BodyMetrics.subcutaneous_fat_percentage",
    "قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_فات_سكور": "qn_scale_ble.body_metrics.BodyMetrics.fat_score",
    "قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_فات_فري_ويغت": "qn_scale_ble.body_metrics.BodyMetrics.fat_free_weight",
    "قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_فيسيرال_فات_قيمة": "qn_scale_ble.body_metrics.BodyMetrics.visceral_fat_value",
    "قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_موسكل_ماس": "qn_scale_ble.body_metrics.BodyMetrics.muscle_mass",
    "قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_ميتابوليك_اج": "qn_scale_ble.body_metrics.BodyMetrics.metabolic_age",
    "قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_هيلث_سكور": "qn_scale_ble.body_metrics.BodyMetrics.health_score",
    "قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_ويغت_سكور": "qn_scale_ble.body_metrics.BodyMetrics.weight_score",
    "قن_سكال_بل_بودي_ميتريكس_سيكس": "qn_scale_ble.body_metrics.Sex",
    "قن_سكال_بل_بودي_ميتريكس_قن_سكال_ويث_بودي_ميتريكس": "qn_scale_ble.body_metrics.QnScaleWithBodyMetrics",
}

QN_SCALE_BLE_CONSTS = {
    "قن_سكال_بل_بارسير_SCALE_UNIX_تيميستامب_وفسيت": "qn_scale_ble.parser.SCALE_UNIX_TIMESTAMP_OFFSET",
    "قن_سكال_بل_بارسير_SW_ريفيسيون_نص_تشاراكتيريستيك_UUID": "qn_scale_ble.parser.SW_REVISION_STRING_CHARACTERISTIC_UUID",
    "قن_سكال_بل_بارسير_باتيري_LEVEL_تشاراكتيريستيك_UUID": "qn_scale_ble.parser.BATTERY_LEVEL_CHARACTERISTIC_UUID",
    "قن_سكال_بل_بارسير_ديسبلي_UNIT_KEY": "qn_scale_ble.parser.DISPLAY_UNIT_KEY",
    "قن_سكال_بل_بارسير_كوستوم1_ميسوريمينت_تشاراكتيريستيك_التيرناتيف": "qn_scale_ble.parser.CUSTOM1_MEASUREMENT_CHARACTERISTIC_ALTERNATIVE",
    "قن_سكال_بل_بارسير_كوستوم3_ميسوريمينت_تشاراكتيريستيك_التيرناتيف": "qn_scale_ble.parser.CUSTOM3_MEASUREMENT_CHARACTERISTIC_ALTERNATIVE",
    "قن_سكال_بل_بارسير_مانوفاكتورير_نص_تشاراكتيريستيك_UUID": "qn_scale_ble.parser.MANUFACTURER_STRING_CHARACTERISTIC_UUID",
    "قن_سكال_بل_بارسير_ويغت_KEY": "qn_scale_ble.parser.WEIGHT_KEY",
    "قن_سكال_بل_بارسير_ويغت_ميسوريمينت_سيرفيك_التيرناتيف": "qn_scale_ble.parser.WEIGHT_MEASUREMENT_SERVICE_ALTERNATIVE",
    "قن_سكال_بل_بارسير_ويغت_ونيت_KG": "qn_scale_ble.parser.WeightUnit.KG",
    "قن_سكال_بل_بارسير_ويغت_ونيت_LB": "qn_scale_ble.parser.WeightUnit.LB",
    "قن_سكال_بل_بارسير_ويغت_ونيت_ST": "qn_scale_ble.parser.WeightUnit.ST",
    "قن_سكال_بل_بارسير_يمبيدانك_KEY": "qn_scale_ble.parser.IMPEDANCE_KEY",
    "قن_سكال_بل_بلويتوث_IS_LINUX": "qn_scale_ble.bluetooth.IS_LINUX",
    "قن_سكال_بل_بلويتوث_IS_MACOS": "qn_scale_ble.bluetooth.IS_MACOS",
    "قن_سكال_بل_بلويتوث_سيستيم": "qn_scale_ble.bluetooth.SYSTEM",
    "قن_سكال_بل_بودي_ميتريكس_ويغت_KEY": "qn_scale_ble.body_metrics.WEIGHT_KEY",
    "قن_سكال_بل_بودي_ميتريكس_يمبيدانك_KEY": "qn_scale_ble.body_metrics.IMPEDANCE_KEY",
    "قن_سكال_بل_كونست_ALIRO_تشاراكتيريستيك_UUID": "qn_scale_ble.const.ALIRO_CHARACTERISTIC_UUID",
    "قن_سكال_بل_كونست_SW_ريفيسيون_نص_تشاراكتيريستيك_UUID": "qn_scale_ble.const.SW_REVISION_STRING_CHARACTERISTIC_UUID",
    "قن_سكال_بل_كونست_UNIT_حدّث_كوماند": "qn_scale_ble.const.UNIT_UPDATE_COMMAND",
    "قن_سكال_بل_كونست_باتيري_LEVEL_تشاراكتيريستيك_UUID": "qn_scale_ble.const.BATTERY_LEVEL_CHARACTERISTIC_UUID",
    "قن_سكال_بل_كونست_ديسبلي_UNIT_KEY": "qn_scale_ble.const.DISPLAY_UNIT_KEY",
    "قن_سكال_بل_كونست_مانوفاكتورير_نص_تشاراكتيريستيك_UUID": "qn_scale_ble.const.MANUFACTURER_STRING_CHARACTERISTIC_UUID",
    "قن_سكال_بل_كونست_ويغت_KEY": "qn_scale_ble.const.WEIGHT_KEY",
    "قن_سكال_بل_كونست_ويغت_تشاراكتيريستيك_UUID_نوتيفي": "qn_scale_ble.const.WEIGHT_CHARACTERISTIC_UUID_NOTIFY",
    "قن_سكال_بل_كونست_يمبيدانك_KEY": "qn_scale_ble.const.IMPEDANCE_KEY",
    "قن_سكال_بل_ويغت_KEY": "qn_scale_ble.WEIGHT_KEY",
    "قن_سكال_بل_يمبيدانك_KEY": "qn_scale_ble.IMPEDANCE_KEY",
}

IMPORT_MODULES = ['qn_scale_ble', 'qn_scale_ble.bluetooth', 'qn_scale_ble.body_metrics', 'qn_scale_ble.const', 'qn_scale_ble.parser']
IMPORT_CHECK = r"(?<![\w.])(?:qn_scale_ble)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QN_SCALE_BLE_HELP = [
    "# qn_scale_ble - مكتبة qn_scale_ble للغة APL",
]

_QN_SCALE_BLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qn_scale_ble_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QN_SCALE_BLE_CONSTS:
        return QN_SCALE_BLE_CONSTS[word]
    if word in QN_SCALE_BLE_FUNCS:
        return QN_SCALE_BLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QN_SCALE_BLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QN_SCALE_BLE_TOKEN.sub(_qn_scale_ble_replace, text)
