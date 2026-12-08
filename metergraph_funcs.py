"""مولّد تلقائياً — مكتبة metergraph لـ APL.

مكتبة metergraph للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية metergraph، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

METERGRAPH_FUNCS = {
    "ميتيرجراف_ريكورد_اوتكوم": "metergraph.record_outcome",
    "ميتيرجراف_شوتدون": "metergraph.shutdown",
    "ميتيرجراف_فلوش": "metergraph.flush",
    "ميتيرجراف_موديل_فور": "metergraph.model_for",
    "ميتيرجراف_وبينتيليميتري_افتح_تيليميتري_سبان_خطأ": "metergraph.opentelemetry.OpenTelemetrySpanError",
    "ميتيرجراف_وبينتيليميتري_ميتيرجراف_جين_AI_يكسبورتير": "metergraph.opentelemetry.MetergraphGenAIExporter",
    "ميتيرجراف_وبينتيليميتري_ميتيرجراف_جين_AI_يكسبورتير_شوتدون": "metergraph.opentelemetry.MetergraphGenAIExporter.shutdown",
    "ميتيرجراف_وبينتيليميتري_ميتيرجراف_جين_AI_يكسبورتير_فورك_فلوش": "metergraph.opentelemetry.MetergraphGenAIExporter.force_flush",
    "ميتيرجراف_وبينتيليميتري_ميتيرجراف_جين_AI_يكسبورتير_يكسبورت": "metergraph.opentelemetry.MetergraphGenAIExporter.export",
    "ميتيرجراف_وراب": "metergraph.wrap",
    "ميتيرجراف_ينيت": "metergraph.init",
}

METERGRAPH_CONSTS = {
    "ميتيرجراف_SDK_فيرسيون": "metergraph.SDK_VERSION",
    "ميتيرجراف_افتراضي_TEXT_MAX_BYTES": "metergraph.DEFAULT_TEXT_MAX_BYTES",
    "ميتيرجراف_افتراضي_ينجيست_URL": "metergraph.DEFAULT_INGEST_URL",
    "ميتيرجراف_وبينتيليميتري_دياليكت_لانجفوس": "metergraph.opentelemetry.DIALECT_LANGFUSE",
    "ميتيرجراف_وبينتيليميتري_ليتيلم_SCOPE": "metergraph.opentelemetry.LITELLM_SCOPE",
}

IMPORT_MODULES = ['metergraph', 'metergraph.opentelemetry']
IMPORT_CHECK = r"(?<![\w.])(?:metergraph)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

METERGRAPH_HELP = [
    "# metergraph - مكتبة metergraph للغة APL",
]

_METERGRAPH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _metergraph_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in METERGRAPH_CONSTS:
        return METERGRAPH_CONSTS[word]
    if word in METERGRAPH_FUNCS:
        return METERGRAPH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def METERGRAPH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _METERGRAPH_TOKEN.sub(_metergraph_replace, text)
