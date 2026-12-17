"""مولّد تلقائياً — مكتبة esi_utils_vectors لـ APL.

مكتبة esi_utils_vectors للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية esi_utils_vectors، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ESI_UTILS_VECTORS_FUNCS = {
    "يسي_وتيلس_فيكتورس_بوينت_بوينت": "esi_utils_vectors.point.Point",
    "يسي_وتيلس_فيكتورس_بوينت_بوينت_ازيموث": "esi_utils_vectors.point.Point.azimuth",
    "يسي_وتيلس_فيكتورس_تينسور_بلان_إلى_تينسور": "esi_utils_vectors.tensor.plane_to_tensor",
    "يسي_وتيلس_فيكتورس_تينسور_فيل_تينسور_فروم_انجليس": "esi_utils_vectors.tensor.fill_tensor_from_angles",
    "يسي_وتيلس_فيكتورس_تينسور_فيل_تينسور_فروم_كومبونينتس": "esi_utils_vectors.tensor.fill_tensor_from_components",
    "يسي_وتيلس_فيكتورس_فيكتور_فيكتور": "esi_utils_vectors.vector.Vector",
    "يسي_وتيلس_فيكتورس_فيكتور_فيكتور_إلى_بوينت": "esi_utils_vectors.vector.Vector.toPoint",
    "يسي_وتيلس_فيكتورس_فيكتور_فيكتور_جلب_اري": "esi_utils_vectors.vector.Vector.getArray",
    "يسي_وتيلس_فيكتورس_فيكتور_فيكتور_جلب_صف": "esi_utils_vectors.vector.Vector.getTuple",
    "يسي_وتيلس_فيكتورس_فيكتور_فيكتور_دوت": "esi_utils_vectors.vector.Vector.dot",
    "يسي_وتيلس_فيكتورس_فيكتور_فيكتور_ديستانك": "esi_utils_vectors.vector.Vector.distance",
    "يسي_وتيلس_فيكتورس_فيكتور_فيكتور_فروم_بوينت": "esi_utils_vectors.vector.Vector.fromPoint",
    "يسي_وتيلس_فيكتورس_فيكتور_فيكتور_فروم_صف": "esi_utils_vectors.vector.Vector.fromTuple",
    "يسي_وتيلس_فيكتورس_فيكتور_فيكتور_كروس": "esi_utils_vectors.vector.Vector.cross",
    "يسي_وتيلس_فيكتورس_فيكتور_فيكتور_ماج": "esi_utils_vectors.vector.Vector.mag",
    "يسي_وتيلس_فيكتورس_فيكتور_فيكتور_نورم": "esi_utils_vectors.vector.Vector.norm",
    "يسي_وتيلس_فيكتورس_يسيف_لاتلون_2_يسيف": "esi_utils_vectors.ecef.latlon2ecef",
    "يسي_وتيلس_فيكتورس_يسيف_يسيف_2_لاتلون": "esi_utils_vectors.ecef.ecef2latlon",
}

ESI_UTILS_VECTORS_CONSTS = {
    "يسي_وتيلس_فيكتورس_يسيف_WGS84_A": "esi_utils_vectors.ecef.WGS84_A",
    "يسي_وتيلس_فيكتورس_يسيف_WGS84_E": "esi_utils_vectors.ecef.WGS84_E",
    "يسي_وتيلس_فيكتورس_يسيف_ديجريس_TO_راديانس": "esi_utils_vectors.ecef.DEGREES_TO_RADIANS",
    "يسي_وتيلس_فيكتورس_يسيف_راديانس_TO_ديجريس": "esi_utils_vectors.ecef.RADIANS_TO_DEGREES",
}

IMPORT_MODULES = ['esi_utils_vectors', 'esi_utils_vectors.ecef', 'esi_utils_vectors.point', 'esi_utils_vectors.tensor', 'esi_utils_vectors.vector']
IMPORT_CHECK = r"(?<![\w.])(?:esi_utils_vectors)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ESI_UTILS_VECTORS_HELP = [
    "# esi_utils_vectors - مكتبة esi_utils_vectors للغة APL",
]

_ESI_UTILS_VECTORS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _esi_utils_vectors_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ESI_UTILS_VECTORS_CONSTS:
        return ESI_UTILS_VECTORS_CONSTS[word]
    if word in ESI_UTILS_VECTORS_FUNCS:
        return ESI_UTILS_VECTORS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ESI_UTILS_VECTORS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ESI_UTILS_VECTORS_TOKEN.sub(_esi_utils_vectors_replace, text)
