"""مولّد تلقائياً — مكتبة atlassian_doc_builder لـ APL.

مكتبة atlassian_doc_builder للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية atlassian_doc_builder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ATLASSIAN_DOC_BUILDER_FUNCS = {
    "اتلاسيان_دوك_بويلدير_ادف_تابل_ADF_تابل": "atlassian_doc_builder.adf_table.ADFTable",
    "اتلاسيان_دوك_بويلدير_ادف_تابل_ADF_تابل_ألحق_رو": "atlassian_doc_builder.adf_table.ADFTable.append_row",
    "اتلاسيان_دوك_بويلدير_ادف_تابل_ADF_تابل_إنشاء": "atlassian_doc_builder.adf_table.ADFTable.create",
    "اتلاسيان_دوك_بويلدير_ادف_تابل_ADF_تابل_رو": "atlassian_doc_builder.adf_table.ADFTableRow",
    "اتلاسيان_دوك_بويلدير_ادف_تابل_ADF_تابل_رو_إنشاء": "atlassian_doc_builder.adf_table.ADFTableRow.create",
    "اتلاسيان_دوك_بويلدير_ادف_تابل_ADF_تابل_رو_مدّد_كونتينت": "atlassian_doc_builder.adf_table.ADFTableRow.extend_content",
    "اتلاسيان_دوك_بويلدير_ادف_تابل_ADF_تابل_مدّد_كونتينت": "atlassian_doc_builder.adf_table.ADFTable.extend_content",
    "اتلاسيان_دوك_بويلدير_ادف_سيمبل_ADF_بلاسيهولدير": "atlassian_doc_builder.adf_simple.ADFPlaceholder",
    "اتلاسيان_دوك_بويلدير_ادف_سيمبل_ADF_تاريخ": "atlassian_doc_builder.adf_simple.ADFDate",
    "اتلاسيان_دوك_بويلدير_ادف_سيمبل_ADF_ستاتوس": "atlassian_doc_builder.adf_simple.ADFStatus",
    "اتلاسيان_دوك_بويلدير_ادف_سيمبل_ADF_مينتيون": "atlassian_doc_builder.adf_simple.ADFMention",
    "اتلاسيان_دوك_بويلدير_ادف_سيمبل_ADF_نص": "atlassian_doc_builder.adf_simple.ADFText",
    "اتلاسيان_دوك_بويلدير_ادف_كونتينت_نود_ADF_بانيل": "atlassian_doc_builder.adf_content_node.ADFPanel",
    "اتلاسيان_دوك_بويلدير_ادف_كونتينت_نود_ADF_تاسك_عنصر": "atlassian_doc_builder.adf_content_node.ADFTaskItem",
    "اتلاسيان_دوك_بويلدير_ادف_كونتينت_نود_ADF_تاسك_قائمة": "atlassian_doc_builder.adf_content_node.ADFTaskList",
    "اتلاسيان_دوك_بويلدير_ادف_كونتينت_نود_ADF_دوك": "atlassian_doc_builder.adf_content_node.ADFDoc",
    "اتلاسيان_دوك_بويلدير_ادف_كونتينت_نود_ADF_دوك_فاليدات": "atlassian_doc_builder.adf_content_node.ADFDoc.validate",
    "اتلاسيان_دوك_بويلدير_ادف_كونتينت_نود_ADF_كود_بلوك": "atlassian_doc_builder.adf_content_node.ADFCodeBlock",
    "اتلاسيان_دوك_بويلدير_ادف_كونتينت_نود_ADF_كونتينت_وبجيكت": "atlassian_doc_builder.adf_content_node.ADFContentObject",
    "اتلاسيان_دوك_بويلدير_ادف_كونتينت_نود_ADF_هيدينج": "atlassian_doc_builder.adf_content_node.ADFHeading",
    "اتلاسيان_دوك_بويلدير_ادف_كونتينت_نود_ADF_يكسباند": "atlassian_doc_builder.adf_content_node.ADFExpand",
    "اتلاسيان_دوك_بويلدير_ادف_ماركس_ADF_اليجنمينت": "atlassian_doc_builder.adf_marks.ADFAlignment",
    "اتلاسيان_دوك_بويلدير_ادف_ماركس_ADF_بريكاوت": "atlassian_doc_builder.adf_marks.ADFBreakout",
    "اتلاسيان_دوك_بويلدير_ادف_ماركس_ADF_سوبسوب": "atlassian_doc_builder.adf_marks.ADFSubsup",
    "اتلاسيان_دوك_بويلدير_ادف_ماركس_ADF_لينك": "atlassian_doc_builder.adf_marks.ADFLink",
    "اتلاسيان_دوك_بويلدير_ادف_ماركس_ADF_نص_كولور": "atlassian_doc_builder.adf_marks.ADFTextColor",
    "اتلاسيان_دوك_بويلدير_ادف_ماركس_ADF_يندينتاتيون": "atlassian_doc_builder.adf_marks.ADFIndentation",
    "اتلاسيان_دوك_بويلدير_ادف_وبجيكت_ADF_وبجيكت": "atlassian_doc_builder.adf_object.ADFObject",
    "اتلاسيان_دوك_بويلدير_ادف_وبجيكت_ADF_وبجيكت_أضف": "atlassian_doc_builder.adf_object.ADFObject.add",
    "اتلاسيان_دوك_بويلدير_ادف_وبجيكت_ADF_وبجيكت_ابلي_فاريابل": "atlassian_doc_builder.adf_object.ADFObject.apply_variable",
    "اتلاسيان_دوك_بويلدير_ادف_وبجيكت_ADF_وبجيكت_اسيجن_معلومات": "atlassian_doc_builder.adf_object.ADFObject.assign_info",
    "اتلاسيان_دوك_بويلدير_ادف_وبجيكت_ADF_وبجيكت_جلب_آخر_نود_كلاس": "atlassian_doc_builder.adf_object.ADFObject.get_last_node_class",
    "اتلاسيان_دوك_بويلدير_ادف_وبجيكت_ADF_وبجيكت_ريندير": "atlassian_doc_builder.adf_object.ADFObject.render",
    "اتلاسيان_دوك_بويلدير_ادف_وبجيكت_ADF_وبجيكت_مدّد_كونتينت": "atlassian_doc_builder.adf_object.ADFObject.extend_content",
    "اتلاسيان_دوك_بويلدير_ادف_وبجيكت_ADF_وبجيكت_نود_كلاس_فاكتوري": "atlassian_doc_builder.adf_object.ADFObject.node_class_factory",
    "اتلاسيان_دوك_بويلدير_ادف_وبجيكت_ADF_وبجيكت_ونيمبليمينتيد_نوديس": "atlassian_doc_builder.adf_object.ADFObject.unimplemented_nodes",
    "اتلاسيان_دوك_بويلدير_ادف_وبجيكت_حمّل_ادف": "atlassian_doc_builder.adf_object.load_adf",
}

ATLASSIAN_DOC_BUILDER_CONSTS = {
    "اتلاسيان_دوك_بويلدير_ادف_وبجيكت_افتراضي_ستشيما_URL": "atlassian_doc_builder.adf_object.DEFAULT_SCHEMA_URL",
}

IMPORT_MODULES = ['atlassian_doc_builder', 'atlassian_doc_builder.adf_content_node', 'atlassian_doc_builder.adf_marks', 'atlassian_doc_builder.adf_object', 'atlassian_doc_builder.adf_simple', 'atlassian_doc_builder.adf_table']
IMPORT_CHECK = r"(?<![\w.])(?:atlassian_doc_builder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ATLASSIAN_DOC_BUILDER_HELP = [
    "# atlassian_doc_builder - مكتبة atlassian_doc_builder للغة APL",
]

_ATLASSIAN_DOC_BUILDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _atlassian_doc_builder_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ATLASSIAN_DOC_BUILDER_CONSTS:
        return ATLASSIAN_DOC_BUILDER_CONSTS[word]
    if word in ATLASSIAN_DOC_BUILDER_FUNCS:
        return ATLASSIAN_DOC_BUILDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ATLASSIAN_DOC_BUILDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ATLASSIAN_DOC_BUILDER_TOKEN.sub(_atlassian_doc_builder_replace, text)
