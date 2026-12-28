"""مولّد تلقائياً — مكتبة context_portal_mcp لـ APL.

مكتبة context_portal_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية context_portal_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONTEXT_PORTAL_MCP_FUNCS = {
    "مكتبة_مين_اقرأ_روت": "context_portal_mcp.main.read_root",
    "مكتبة_مين_تول_احذف_بروجريس_حسب_يد": "context_portal_mcp.main.tool_delete_progress_by_id",
    "مكتبة_مين_تول_احذف_ديسيسيون_حسب_يد": "context_portal_mcp.main.tool_delete_decision_by_id",
    "مكتبة_مين_تول_احذف_سيستيم_باتيرن_حسب_يد": "context_portal_mcp.main.tool_delete_system_pattern_by_id",
    "مكتبة_مين_تول_احذف_كوستوم_بيانات": "context_portal_mcp.main.tool_delete_custom_data",
    "مكتبة_مين_تول_باتش_سجل_عناصر": "context_portal_mcp.main.tool_batch_log_items",
    "مكتبة_مين_تول_جلب_اكتيف_كونتيكست": "context_portal_mcp.main.tool_get_active_context",
    "مكتبة_مين_تول_جلب_بروجريس": "context_portal_mcp.main.tool_get_progress",
    "مكتبة_مين_تول_جلب_ديسيسيونس": "context_portal_mcp.main.tool_get_decisions",
    "مكتبة_مين_تول_جلب_ريسينت_اكتيفيتي_سوماري": "context_portal_mcp.main.tool_get_recent_activity_summary",
    "مكتبة_مين_تول_جلب_سيستيم_باتيرنس": "context_portal_mcp.main.tool_get_system_patterns",
    "مكتبة_مين_تول_جلب_ضرب_كونتيكست": "context_portal_mcp.main.tool_get_product_context",
    "مكتبة_مين_تول_جلب_عنصر_هيستوري": "context_portal_mcp.main.tool_get_item_history",
    "مكتبة_مين_تول_جلب_كوستوم_بيانات": "context_portal_mcp.main.tool_get_custom_data",
    "مكتبة_مين_تول_جلب_كونبورت_ستشيما": "context_portal_mcp.main.tool_get_conport_schema",
    "مكتبة_مين_تول_جلب_لينكيد_عناصر": "context_portal_mcp.main.tool_get_linked_items",
    "مكتبة_مين_تول_جلب_وركسباك_ديتيكتيون_معلومات": "context_portal_mcp.main.tool_get_workspace_detection_info",
    "مكتبة_مين_تول_حدّث_اكتيف_كونتيكست": "context_portal_mcp.main.tool_update_active_context",
    "مكتبة_مين_تول_حدّث_بروجريس": "context_portal_mcp.main.tool_update_progress",
    "مكتبة_مين_تول_حدّث_ضرب_كونتيكست": "context_portal_mcp.main.tool_update_product_context",
    "مكتبة_مين_تول_سجل_بروجريس": "context_portal_mcp.main.tool_log_progress",
    "مكتبة_مين_تول_سجل_ديسيسيون": "context_portal_mcp.main.tool_log_decision",
    "مكتبة_مين_تول_سجل_سيستيم_باتيرن": "context_portal_mcp.main.tool_log_system_pattern",
    "مكتبة_مين_تول_سجل_كوستوم_بيانات": "context_portal_mcp.main.tool_log_custom_data",
    "مكتبة_مين_تول_سيرتش_بروجيكت_جلوساري_فتس": "context_portal_mcp.main.tool_search_project_glossary_fts",
    "مكتبة_مين_تول_سيرتش_ديسيسيونس_فتس": "context_portal_mcp.main.tool_search_decisions_fts",
    "مكتبة_مين_تول_سيرتش_كوستوم_بيانات_قيمة_فتس": "context_portal_mcp.main.tool_search_custom_data_value_fts",
    "مكتبة_مين_تول_سيمانتيك_سيرتش_كونبورت": "context_portal_mcp.main.tool_semantic_search_conport",
    "مكتبة_مين_تول_لينك_كونبورت_عناصر": "context_portal_mcp.main.tool_link_conport_items",
    "مكتبة_مين_تول_يكسبورت_كونبورت_إلى_ماركدون": "context_portal_mcp.main.tool_export_conport_to_markdown",
    "مكتبة_مين_تول_يمبورت_ماركدون_إلى_كونبورت": "context_portal_mcp.main.tool_import_markdown_to_conport",
    "مكتبة_مين_سيتوب_تسجيل": "context_portal_mcp.main.setup_logging",
    "مكتبة_مين_كلي_ينتري_بوينت": "context_portal_mcp.main.cli_entry_point",
    "مكتبة_مين_كونبورت_ليفيسبان": "context_portal_mcp.main.conport_lifespan",
    "مكتبة_مين_مين_لوجيك": "context_portal_mcp.main.main_logic",
}

CONTEXT_PORTAL_MCP_CONSTS = {
    "مكتبة_مين_كونبورت_فيرسيون": "context_portal_mcp.main.CONPORT_VERSION",
}

IMPORT_MODULES = ['context_portal_mcp', 'context_portal_mcp.main']
IMPORT_CHECK = r"(?<![\w.])(?:context_portal_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONTEXT_PORTAL_MCP_HELP = [
    "# context_portal_mcp - مكتبة context_portal_mcp للغة APL",
]

_CONTEXT_PORTAL_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _context_portal_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONTEXT_PORTAL_MCP_CONSTS:
        return CONTEXT_PORTAL_MCP_CONSTS[word]
    if word in CONTEXT_PORTAL_MCP_FUNCS:
        return CONTEXT_PORTAL_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONTEXT_PORTAL_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONTEXT_PORTAL_MCP_TOKEN.sub(_context_portal_mcp_replace, text)
