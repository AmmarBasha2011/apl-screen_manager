"""مولّد تلقائياً — مكتبة screen_manager لـ APL.

مكتبة screen_session_manager للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية screen_session_manager، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCREEN_MANAGER_FUNCS = {
    "سكرين_سيسيون_ماناجير_اجينت_يد_ديتيكتيون_جلب_سكرين_سيسيون_اسم": "screen_session_manager.agent_id_detection.get_screen_session_name",
    "سكرين_سيسيون_ماناجير_اجينت_يد_ديتيكتيون_جلب_سيسيون_كونتيكست": "screen_session_manager.agent_id_detection.get_session_context",
    "سكرين_سيسيون_ماناجير_اجينت_يد_ديتيكتيون_جلب_كل_يدينتيفيرس": "screen_session_manager.agent_id_detection.get_all_identifiers",
    "سكرين_سيسيون_ماناجير_اجينت_يد_ديتيكتيون_جلب_كلاود_اجينت_يد": "screen_session_manager.agent_id_detection.get_claude_agent_id",
    "سكرين_سيسيون_ماناجير_اجينت_يد_ديتيكتيون_ضبط_كلاود_اجينت_يد_ينف": "screen_session_manager.agent_id_detection.set_claude_agent_id_env",
    "سكرين_سيسيون_ماناجير_اجينت_يد_ديتيكتيون_مين": "screen_session_manager.agent_id_detection.main",
    "سكرين_سيسيون_ماناجير_اجينت_يد_ديتيكتيون_هل_ين_تموكس_سيسيون": "screen_session_manager.agent_id_detection.is_in_tmux_session",
    "سكرين_سيسيون_ماناجير_اجينت_يد_ديتيكتيون_هل_ين_سكرين_سيسيون": "screen_session_manager.agent_id_detection.is_in_screen_session",
    "سكرين_سيسيون_ماناجير_برومبت_ديتيكتيون_جلب_برومبت_انتظار_هينت": "screen_session_manager.prompt_detection.get_prompt_wait_hint",
    "سكرين_سيسيون_ماناجير_برومبت_ديتيكتيون_ديتيكت_برومبت_حالة": "screen_session_manager.prompt_detection.detect_prompt_state",
    "سكرين_سيسيون_ماناجير_برومبت_ديتيكتيون_هل_ريدي_فور_ينبوت": "screen_session_manager.prompt_detection.is_ready_for_input",
    "سكرين_سيسيون_ماناجير_كلي_إنشاء_كوماند": "screen_session_manager.cli.create_command",
    "سكرين_سيسيون_ماناجير_كلي_إنشاء_ور_اتاتش_كوماند": "screen_session_manager.cli.create_or_attach_command",
    "سكرين_سيسيون_ماناجير_كلي_اتاتش_كوماند": "screen_session_manager.cli.attach_command",
    "سكرين_سيسيون_ماناجير_كلي_سيرف_كوماند": "screen_session_manager.cli.serve_command",
    "سكرين_سيسيون_ماناجير_كلي_سيند_كوماند_كمد": "screen_session_manager.cli.send_command_cmd",
    "سكرين_سيسيون_ماناجير_كلي_سيند_كوماندس_كمد": "screen_session_manager.cli.send_commands_cmd",
    "سكرين_سيسيون_ماناجير_كلي_سيند_ملف_كمد": "screen_session_manager.cli.send_file_cmd",
    "سكرين_سيسيون_ماناجير_كلي_قائمة_كوماند": "screen_session_manager.cli.list_command",
    "سكرين_سيسيون_ماناجير_كلي_كابتور_كوماند": "screen_session_manager.cli.capture_command",
    "سكرين_سيسيون_ماناجير_كلي_كلينوب_كوماند": "screen_session_manager.cli.cleanup_command",
    "سكرين_سيسيون_ماناجير_كلي_معلومات_كوماند": "screen_session_manager.cli.info_command",
    "سكرين_سيسيون_ماناجير_كلي_مين": "screen_session_manager.cli.main",
}

SCREEN_MANAGER_CONSTS = {
}

IMPORT_MODULES = ['screen_session_manager', 'screen_session_manager.ScreenSessionManager', 'screen_session_manager.agent_id_detection', 'screen_session_manager.cli', 'screen_session_manager.prompt_detection']
IMPORT_CHECK = r"(?<![\w.])(?:screen_session_manager)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCREEN_MANAGER_HELP = [
    "# screen_manager - مكتبة screen_session_manager للغة APL",
]

_SCREEN_MANAGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _screen_manager_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCREEN_MANAGER_CONSTS:
        return SCREEN_MANAGER_CONSTS[word]
    if word in SCREEN_MANAGER_FUNCS:
        return SCREEN_MANAGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCREEN_MANAGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCREEN_MANAGER_TOKEN.sub(_screen_manager_replace, text)
