"""مولّد تلقائياً — مكتبة robotframework_pythonlibcore لـ APL.

مكتبة robotlibcore للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية robotlibcore، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROBOTFRAMEWORK_PYTHONLIBCORE_FUNCS = {
    "روبوتليبكور_بلوجين_بارسير_بلوجين_بارسير": "robotlibcore.plugin.parser.PluginParser",
    "روبوتليبكور_بلوجين_بارسير_بلوجين_بارسير_بارس_بلوجينس": "robotlibcore.plugin.parser.PluginParser.parse_plugins",
    "روبوتليبكور_بلوجين_بارسير_بلوجين_بارسير_جلب_بلوجين_كيوردس": "robotlibcore.plugin.parser.PluginParser.get_plugin_keywords",
    "روبوتليبكور_كور_ديناميك_ديناميك_كور": "robotlibcore.core.dynamic.DynamicCore",
    "روبوتليبكور_كور_ديناميك_ديناميك_كور_جلب_كيورد_أنواع": "robotlibcore.core.dynamic.DynamicCore.get_keyword_types",
    "روبوتليبكور_كور_ديناميك_ديناميك_كور_جلب_كيورد_ارجومينتس": "robotlibcore.core.dynamic.DynamicCore.get_keyword_arguments",
    "روبوتليبكور_كور_ديناميك_ديناميك_كور_جلب_كيورد_تاجس": "robotlibcore.core.dynamic.DynamicCore.get_keyword_tags",
    "روبوتليبكور_كور_ديناميك_ديناميك_كور_جلب_كيورد_دوكومينتاتيون": "robotlibcore.core.dynamic.DynamicCore.get_keyword_documentation",
    "روبوتليبكور_كور_ديناميك_ديناميك_كور_جلب_كيورد_ساورك": "robotlibcore.core.dynamic.DynamicCore.get_keyword_source",
    "روبوتليبكور_كور_ديناميك_ديناميك_كور_شغّل_كيورد": "robotlibcore.core.dynamic.DynamicCore.run_keyword",
    "روبوتليبكور_كور_هيبريد_هيبريد_كور": "robotlibcore.core.hybrid.HybridCore",
    "روبوتليبكور_كور_هيبريد_هيبريد_كور_أضف_ليبراري_كومبونينتس": "robotlibcore.core.hybrid.HybridCore.add_library_components",
    "روبوتليبكور_كور_هيبريد_هيبريد_كور_جلب_كيورد_ناميس": "robotlibcore.core.hybrid.HybridCore.get_keyword_names",
    "روبوتليبكور_كيوردس_بويلدير_كيورد_بويلدير": "robotlibcore.keywords.builder.KeywordBuilder",
    "روبوتليبكور_كيوردس_بويلدير_كيورد_بويلدير_بويلد": "robotlibcore.keywords.builder.KeywordBuilder.build",
    "روبوتليبكور_كيوردس_بويلدير_كيورد_بويلدير_جلب_دوك": "robotlibcore.keywords.builder.KeywordBuilder.get_doc",
    "روبوتليبكور_كيوردس_بويلدير_كيورد_بويلدير_ونوراب": "robotlibcore.keywords.builder.KeywordBuilder.unwrap",
    "روبوتليبكور_كيوردس_سبيسيفيكاتيون_كيورد_سبيسيفيكاتيون": "robotlibcore.keywords.specification.KeywordSpecification",
    "روبوتليبكور_وتيلس_مودول": "robotlibcore.utils.Module",
    "روبوتليبكور_وتيلس_يكسيبتيونس_بلوجين_خطأ": "robotlibcore.utils.exceptions.PluginError",
    "روبوتليبكور_وتيلس_يكسيبتيونس_بيثون_ليب_كور_استثناء": "robotlibcore.utils.exceptions.PythonLibCoreException",
    "روبوتليبكور_وتيلس_يكسيبتيونس_نو_كيورد_فاوند": "robotlibcore.utils.exceptions.NoKeywordFound",
}

ROBOTFRAMEWORK_PYTHONLIBCORE_CONSTS = {
}

IMPORT_MODULES = ['robotlibcore', 'robotlibcore.core.dynamic', 'robotlibcore.core.hybrid', 'robotlibcore.keywords.builder', 'robotlibcore.keywords.specification', 'robotlibcore.plugin.parser', 'robotlibcore.utils', 'robotlibcore.utils.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:robotlibcore)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROBOTFRAMEWORK_PYTHONLIBCORE_HELP = [
    "# robotframework_pythonlibcore - مكتبة robotlibcore للغة APL",
]

_ROBOTFRAMEWORK_PYTHONLIBCORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _robotframework_pythonlibcore_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROBOTFRAMEWORK_PYTHONLIBCORE_CONSTS:
        return ROBOTFRAMEWORK_PYTHONLIBCORE_CONSTS[word]
    if word in ROBOTFRAMEWORK_PYTHONLIBCORE_FUNCS:
        return ROBOTFRAMEWORK_PYTHONLIBCORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROBOTFRAMEWORK_PYTHONLIBCORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROBOTFRAMEWORK_PYTHONLIBCORE_TOKEN.sub(_robotframework_pythonlibcore_replace, text)
