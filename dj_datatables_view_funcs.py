"""مولّد تلقائياً — مكتبة dj_datatables_view لـ APL.

مكتبة dj_datatables_view للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dj_datatables_view، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJ_DATATABLES_VIEW_FUNCS = {
    "دج_داتاتابليس_عرض_أساس_داتاتابل_عرض_أساس_داتاتابل_عرض": "dj_datatables_view.base_datatable_view.BaseDatatableView",
    "دج_داتاتابليس_عرض_أساس_داتاتابل_عرض_داتاتابل_ميكسين": "dj_datatables_view.base_datatable_view.DatatableMixin",
    "دج_داتاتابليس_عرض_أساس_داتاتابل_عرض_داتاتابل_ميكسين_باجينج": "dj_datatables_view.base_datatable_view.DatatableMixin.paging",
    "دج_داتاتابليس_عرض_أساس_داتاتابل_عرض_داتاتابل_ميكسين_بريبار_ريسولتس": "dj_datatables_view.base_datatable_view.DatatableMixin.prepare_results",
    "دج_داتاتابليس_عرض_أساس_داتاتابل_عرض_داتاتابل_ميكسين_جلب_صفّي_ميثود": "dj_datatables_view.base_datatable_view.DatatableMixin.get_filter_method",
    "دج_داتاتابليس_عرض_أساس_داتاتابل_عرض_داتاتابل_ميكسين_جلب_كولومنس": "dj_datatables_view.base_datatable_view.DatatableMixin.get_columns",
    "دج_داتاتابليس_عرض_أساس_داتاتابل_عرض_داتاتابل_ميكسين_جلب_كونتيكست_بيانات": "dj_datatables_view.base_datatable_view.DatatableMixin.get_context_data",
    "دج_داتاتابليس_عرض_أساس_داتاتابل_عرض_داتاتابل_ميكسين_جلب_وردير_كولومنس": "dj_datatables_view.base_datatable_view.DatatableMixin.get_order_columns",
    "دج_داتاتابليس_عرض_أساس_داتاتابل_عرض_داتاتابل_ميكسين_جلب_ينيتيال_كويريسيت": "dj_datatables_view.base_datatable_view.DatatableMixin.get_initial_queryset",
    "دج_داتاتابليس_عرض_أساس_داتاتابل_عرض_داتاتابل_ميكسين_ريندير_كولومن": "dj_datatables_view.base_datatable_view.DatatableMixin.render_column",
    "دج_داتاتابليس_عرض_أساس_داتاتابل_عرض_داتاتابل_ميكسين_صفّي_كويريسيت": "dj_datatables_view.base_datatable_view.DatatableMixin.filter_queryset",
    "دج_داتاتابليس_عرض_أساس_داتاتابل_عرض_داتاتابل_ميكسين_هاندل_استثناء": "dj_datatables_view.base_datatable_view.DatatableMixin.handle_exception",
    "دج_داتاتابليس_عرض_أساس_داتاتابل_عرض_داتاتابل_ميكسين_ورديرينج": "dj_datatables_view.base_datatable_view.DatatableMixin.ordering",
    "دج_داتاتابليس_عرض_أساس_داتاتابل_عرض_داتاتابل_ميكسين_يكستراكت_داتاتابليس_كولومن_بيانات": "dj_datatables_view.base_datatable_view.DatatableMixin.extract_datatables_column_data",
    "دج_داتاتابليس_عرض_أساس_داتاتابل_عرض_داتاتابل_ميكسين_ينيتياليز": "dj_datatables_view.base_datatable_view.DatatableMixin.initialize",
    "دج_داتاتابليس_عرض_ميكسينس_JSON_ريسبونس_عرض": "dj_datatables_view.mixins.JSONResponseView",
    "دج_داتاتابليس_عرض_ميكسينس_JSON_ريسبونس_ميكسين": "dj_datatables_view.mixins.JSONResponseMixin",
    "دج_داتاتابليس_عرض_ميكسينس_JSON_ريسبونس_ميكسين_بوست": "dj_datatables_view.mixins.JSONResponseMixin.post",
    "دج_داتاتابليس_عرض_ميكسينس_JSON_ريسبونس_ميكسين_جلب": "dj_datatables_view.mixins.JSONResponseMixin.get",
    "دج_داتاتابليس_عرض_ميكسينس_JSON_ريسبونس_ميكسين_جلب_جسون_ريسبونس": "dj_datatables_view.mixins.JSONResponseMixin.get_json_response",
    "دج_داتاتابليس_عرض_ميكسينس_JSON_ريسبونس_ميكسين_ريندير_إلى_ريسبونس": "dj_datatables_view.mixins.JSONResponseMixin.render_to_response",
    "دج_داتاتابليس_عرض_ميكسينس_كسول_ينكودير": "dj_datatables_view.mixins.LazyEncoder",
    "دج_داتاتابليس_عرض_ميكسينس_كسول_ينكودير_افتراضي": "dj_datatables_view.mixins.LazyEncoder.default",
}

DJ_DATATABLES_VIEW_CONSTS = {
    "دج_داتاتابليس_عرض_أساس_داتاتابل_عرض_داتاتابل_ميكسين_صفّي_يستارتسويث": "dj_datatables_view.base_datatable_view.DatatableMixin.FILTER_ISTARTSWITH",
    "دج_داتاتابليس_عرض_أساس_داتاتابل_عرض_داتاتابل_ميكسين_صفّي_يكونتينس": "dj_datatables_view.base_datatable_view.DatatableMixin.FILTER_ICONTAINS",
}

IMPORT_MODULES = ['dj_datatables_view', 'dj_datatables_view.base_datatable_view', 'dj_datatables_view.mixins']
IMPORT_CHECK = r"(?<![\w.])(?:dj_datatables_view)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJ_DATATABLES_VIEW_HELP = [
    "# dj_datatables_view - مكتبة dj_datatables_view للغة APL",
]

_DJ_DATATABLES_VIEW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dj_datatables_view_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJ_DATATABLES_VIEW_CONSTS:
        return DJ_DATATABLES_VIEW_CONSTS[word]
    if word in DJ_DATATABLES_VIEW_FUNCS:
        return DJ_DATATABLES_VIEW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJ_DATATABLES_VIEW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJ_DATATABLES_VIEW_TOKEN.sub(_dj_datatables_view_replace, text)
