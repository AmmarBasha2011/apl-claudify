"""مولّد تلقائياً — مكتبة claudify لـ APL.

مكتبة claudify للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية claudify، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLAUDIFY_FUNCS = {
    "كلاوديفي_إعداد_اكتب_سيكريت": "claudify.config.write_secret",
    "كلاوديفي_إعداد_سيتينجس": "claudify.config.Settings",
    "كلاوديفي_إعداد_سيتينجس_حمّل": "claudify.config.Settings.load",
    "كلاوديفي_إعداد_سيتينجس_ساف": "claudify.config.Settings.save",
    "كلاوديفي_إعداد_لان_يب": "claudify.config.lan_ip",
    "كلاوديفي_إعداد_لوكال_توكين": "claudify.config.local_token",
    "كلاوديفي_إعداد_هوم": "claudify.config.home",
    "كلاوديفي_دايمون_ابي_خطأ": "claudify.daemon.ApiError",
    "كلاوديفي_دايمون_بارس_ينفيت_كود": "claudify.daemon.parse_invite_code",
    "كلاوديفي_دايمون_دايمون": "claudify.daemon.Daemon",
    "كلاوديفي_دايمون_دايمون_إيقاف": "claudify.daemon.Daemon.stop",
    "كلاوديفي_دايمون_دايمون_بدء": "claudify.daemon.Daemon.start",
    "كلاوديفي_دايمون_دايمون_تشالينج": "claudify.daemon.Daemon.challenge",
    "كلاوديفي_دايمون_دايمون_ديليفير": "claudify.daemon.Daemon.deliver",
    "كلاوديفي_دايمون_دايمون_زوج_كونفيرم": "claudify.daemon.Daemon.pair_confirm",
    "كلاوديفي_دايمون_دايمون_زوج_هيلو": "claudify.daemon.Daemon.pair_hello",
    "كلاوديفي_دايمون_دايمون_شغّل_فوريفير": "claudify.daemon.Daemon.run_forever",
    "كلاوديفي_دايمون_دايمون_ل_احذف_بير": "claudify.daemon.Daemon.l_remove_peer",
    "كلاوديفي_دايمون_دايمون_ل_اربط": "claudify.daemon.Daemon.l_join",
    "كلاوديفي_دايمون_دايمون_ل_اقرأ": "claudify.daemon.Daemon.l_read",
    "كلاوديفي_دايمون_دايمون_ل_بيرس": "claudify.daemon.Daemon.l_peers",
    "كلاوديفي_دايمون_دايمون_ل_ثريد": "claudify.daemon.Daemon.l_thread",
    "كلاوديفي_دايمون_دايمون_ل_ريبلي": "claudify.daemon.Daemon.l_reply",
    "كلاوديفي_دايمون_دايمون_ل_ريسولف": "claudify.daemon.Daemon.l_resolve",
    "كلاوديفي_دايمون_دايمون_ل_ستاتوس": "claudify.daemon.Daemon.l_status",
    "كلاوديفي_دايمون_دايمون_ل_سيند": "claudify.daemon.Daemon.l_send",
    "كلاوديفي_دايمون_دايمون_ل_شوتدون": "claudify.daemon.Daemon.l_shutdown",
    "كلاوديفي_دايمون_دايمون_ل_نوتيفي": "claudify.daemon.Daemon.l_notify",
    "كلاوديفي_دايمون_دايمون_ل_ينبوكس": "claudify.daemon.Daemon.l_inbox",
    "كلاوديفي_دايمون_دايمون_ل_ينفيت": "claudify.daemon.Daemon.l_invite",
    "كلاوديفي_دايمون_فاليدات_ميساج": "claudify.daemon.validate_message",
    "كلاوديفي_دايمون_ينفيت": "claudify.daemon.Invite",
    "كلاوديفي_ستور_ستور": "claudify.store.Store",
    "كلاوديفي_ستور_ستور_أضف_اوتجوينج": "claudify.store.Store.add_outgoing",
    "كلاوديفي_ستور_ستور_أضف_بير": "claudify.store.Store.add_peer",
    "كلاوديفي_ستور_ستور_أضف_ينكومينج": "claudify.store.Store.add_incoming",
    "كلاوديفي_ستور_ستور_إعادة_محاولة_نو": "claudify.store.Store.retry_now",
    "كلاوديفي_ستور_ستور_احذف_بير": "claudify.store.Store.remove_peer",
    "كلاوديفي_ستور_ستور_بير": "claudify.store.Store.peer",
    "كلاوديفي_ستور_ستور_بيرس": "claudify.store.Store.peers",
    "كلاوديفي_ستور_ستور_تاوتش_بير": "claudify.store.Store.touch_peer",
    "كلاوديفي_ستور_ستور_ثريد": "claudify.store.Store.thread",
    "كلاوديفي_ستور_ستور_ثريد_ونير": "claudify.store.Store.thread_owner",
    "كلاوديفي_ستور_ستور_جد_بير": "claudify.store.Store.find_peer",
    "كلاوديفي_ستور_ستور_خذ_ونوتيفيد": "claudify.store.Store.take_unnotified",
    "كلاوديفي_ستور_ستور_دوي_اوتبوكس": "claudify.store.Store.due_outbox",
    "كلاوديفي_ستور_ستور_ضبط_ثريد_ستاتوس": "claudify.store.Store.set_thread_status",
    "كلاوديفي_ستور_ستور_مارك_إعادة_محاولة": "claudify.store.Store.mark_retry",
    "كلاوديفي_ستور_ستور_مارك_اقرأ": "claudify.store.Store.mark_read",
    "كلاوديفي_ستور_ستور_مارك_ديليفيريد": "claudify.store.Store.mark_delivered",
    "كلاوديفي_ستور_ستور_ميساج": "claudify.store.Store.message",
    "كلاوديفي_ستور_ستور_ونريد_عدد": "claudify.store.Store.unread_count",
    "كلاوديفي_ستور_ستور_ينبوكس": "claudify.store.Store.inbox",
    "كلاوديفي_ستور_وير_بيلود": "claudify.store.wire_payload",
    "كلاوديفي_كريبتو_ب_64_د": "claudify.crypto.b64d",
    "كلاوديفي_كريبتو_ب_64_ي": "claudify.crypto.b64e",
    "كلاوديفي_كريبتو_تشيك_ماك": "claudify.crypto.check_mac",
    "كلاوديفي_كريبتو_جديد_ينفيت_سيكريت": "claudify.crypto.new_invite_secret",
    "كلاوديفي_كريبتو_زوج_ترانسكريبت": "claudify.crypto.pair_transcript",
    "كلاوديفي_كريبتو_زوج_ماك": "claudify.crypto.pair_mac",
    "كلاوديفي_كريبتو_سيكوريتي_خطأ": "claudify.crypto.SecurityError",
    "كلاوديفي_كريبتو_فيريفي_مفتاح": "claudify.crypto.verify_key",
    "كلاوديفي_كريبتو_فينجيربرينت": "claudify.crypto.fingerprint",
    "كلاوديفي_كريبتو_يدينتيتي": "claudify.crypto.Identity",
    "كلاوديفي_كريبتو_يدينتيتي_افتح": "claudify.crypto.Identity.open",
    "كلاوديفي_كريبتو_يدينتيتي_حمّل_ور_إنشاء": "claudify.crypto.Identity.load_or_create",
    "كلاوديفي_كريبتو_يدينتيتي_سيجن_ريسيبت": "claudify.crypto.Identity.sign_receipt",
    "كلاوديفي_كريبتو_يدينتيتي_سيل": "claudify.crypto.Identity.seal",
    "كلاوديفي_كريبتو_يدينتيتي_فيريفي_ريسيبت": "claudify.crypto.Identity.verify_receipt",
    "كلاوديفي_كلي_بويلد_بارسير": "claudify.cli.build_parser",
    "كلاوديفي_كلي_كمد_إيقاف": "claudify.cli.cmd_stop",
    "كلاوديفي_كلي_كمد_اربط": "claudify.cli.cmd_join",
    "كلاوديفي_كلي_كمد_بدء": "claudify.cli.cmd_start",
    "كلاوديفي_كلي_كمد_بيرس": "claudify.cli.cmd_peers",
    "كلاوديفي_كلي_كمد_ثريد": "claudify.cli.cmd_thread",
    "كلاوديفي_كلي_كمد_دايمون": "claudify.cli.cmd_daemon",
    "كلاوديفي_كلي_كمد_ريبلي": "claudify.cli.cmd_reply",
    "كلاوديفي_كلي_كمد_ستاتوس": "claudify.cli.cmd_status",
    "كلاوديفي_كلي_كمد_سيند": "claudify.cli.cmd_send",
    "كلاوديفي_كلي_كمد_مكب": "claudify.cli.cmd_mcp",
    "كلاوديفي_كلي_كمد_هوك": "claudify.cli.cmd_hook",
    "كلاوديفي_كلي_كمد_ونبير": "claudify.cli.cmd_unpair",
    "كلاوديفي_كلي_كمد_ينبوكس": "claudify.cli.cmd_inbox",
    "كلاوديفي_كلي_كمد_ينفيت": "claudify.cli.cmd_invite",
    "كلاوديفي_كلي_كمد_ينيت": "claudify.cli.cmd_init",
    "كلاوديفي_كلي_مين": "claudify.cli.main",
    "كلاوديفي_كلينت_دايمون_خطأ": "claudify.client.DaemonError",
    "كلاوديفي_كلينت_دايمون_ونافيلابل": "claudify.client.DaemonUnavailable",
    "كلاوديفي_كلينت_كلينت": "claudify.client.Client",
    "كلاوديفي_كلينت_كلينت_احذف_بير": "claudify.client.Client.remove_peer",
    "كلاوديفي_كلينت_كلينت_اربط": "claudify.client.Client.join",
    "كلاوديفي_كلينت_كلينت_بيرس": "claudify.client.Client.peers",
    "كلاوديفي_كلينت_كلينت_ثريد": "claudify.client.Client.thread",
    "كلاوديفي_كلينت_كلينت_ريبلي": "claudify.client.Client.reply",
    "كلاوديفي_كلينت_كلينت_ريسولف": "claudify.client.Client.resolve",
    "كلاوديفي_كلينت_كلينت_ستاتوس": "claudify.client.Client.status",
    "كلاوديفي_كلينت_كلينت_سيند": "claudify.client.Client.send",
    "كلاوديفي_كلينت_كلينت_شوتدون": "claudify.client.Client.shutdown",
    "كلاوديفي_كلينت_كلينت_مارك_اقرأ": "claudify.client.Client.mark_read",
    "كلاوديفي_كلينت_كلينت_نوتيفي": "claudify.client.Client.notify",
    "كلاوديفي_كلينت_كلينت_ينبوكس": "claudify.client.Client.inbox",
    "كلاوديفي_كلينت_كلينت_ينسور_دايمون": "claudify.client.Client.ensure_daemon",
    "كلاوديفي_كلينت_كلينت_ينفيت": "claudify.client.Client.invite",
    "كلاوديفي_مكب_سيرفير_تشيك_ينبوكس": "claudify.mcp_server.check_inbox",
    "كلاوديفي_مكب_سيرفير_جلب_ثريد": "claudify.mcp_server.get_thread",
    "كلاوديفي_مكب_سيرفير_ريبلي": "claudify.mcp_server.reply",
    "كلاوديفي_مكب_سيرفير_ريسولف": "claudify.mcp_server.resolve",
    "كلاوديفي_مكب_سيرفير_سيند": "claudify.mcp_server.send",
    "كلاوديفي_مكب_سيرفير_قائمة_بيرس": "claudify.mcp_server.list_peers",
    "كلاوديفي_مكب_سيرفير_كلينت": "claudify.mcp_server.client",
    "كلاوديفي_مكب_سيرفير_مين": "claudify.mcp_server.main",
}

CLAUDIFY_CONSTS = {
    "كلاوديفي_إعداد_افتراضي_LOCAL_PORT": "claudify.config.DEFAULT_LOCAL_PORT",
    "كلاوديفي_إعداد_افتراضي_PEER_PORT": "claudify.config.DEFAULT_PEER_PORT",
    "كلاوديفي_دايمون_MAX_BODY": "claudify.daemon.MAX_BODY",
    "كلاوديفي_دايمون_MAX_REFS": "claudify.daemon.MAX_REFS",
    "كلاوديفي_دايمون_MAX_REF_LEN": "claudify.daemon.MAX_REF_LEN",
    "كلاوديفي_دايمون_MAX_تشالينجيس_PER_PEER": "claudify.daemon.MAX_CHALLENGES_PER_PEER",
    "كلاوديفي_دايمون_MAX_سوبجيكت": "claudify.daemon.MAX_SUBJECT",
    "كلاوديفي_دايمون_تشالينج_TTL": "claudify.daemon.CHALLENGE_TTL",
    "كلاوديفي_دايمون_سيرفيك_TYPE": "claudify.daemon.SERVICE_TYPE",
    "كلاوديفي_دايمون_ينفيت_MAX_هيلوس": "claudify.daemon.INVITE_MAX_HELLOS",
    "كلاوديفي_ستور_ستشيما": "claudify.store.SCHEMA",
    "كلاوديفي_كريبتو_PAIR_دومين": "claudify.crypto.PAIR_DOMAIN",
    "كلاوديفي_كريبتو_ديليفير_دومين": "claudify.crypto.DELIVER_DOMAIN",
    "كلاوديفي_مكب_سيرفير_ينستروكتيونس": "claudify.mcp_server.INSTRUCTIONS",
}

IMPORT_MODULES = ['claudify', 'claudify.cli', 'claudify.client', 'claudify.config', 'claudify.crypto', 'claudify.daemon', 'claudify.mcp_server', 'claudify.store']
IMPORT_CHECK = r"(?<![\w.])(?:claudify)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLAUDIFY_HELP = [
    "# claudify - مكتبة claudify للغة APL",
]

_CLAUDIFY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _claudify_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLAUDIFY_CONSTS:
        return CLAUDIFY_CONSTS[word]
    if word in CLAUDIFY_FUNCS:
        return CLAUDIFY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLAUDIFY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLAUDIFY_TOKEN.sub(_claudify_replace, text)
