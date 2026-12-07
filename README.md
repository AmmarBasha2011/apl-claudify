# مكتبة claudify للغة APL

مكتبة claudify للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `claudify`.

## التثبيت

```
عمار مكتبة تحميل claudify
```

أو من داخل مشروعك:

```apl
استورد claudify
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `claudify`، فلازم تكون متسطبة:

```
pip install claudify
```

## الكلمات اللي بتضيفها

**125 عنصراً عربياً** (الدوال: 111، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كلاوديفي_إعداد_اكتب_سيكريت` | `claudify.config.write_secret` | دالة |
| `كلاوديفي_إعداد_سيتينجس` | `claudify.config.Settings` | دالة |
| `كلاوديفي_إعداد_سيتينجس_حمّل` | `claudify.config.Settings.load` | دالة |
| `كلاوديفي_إعداد_سيتينجس_ساف` | `claudify.config.Settings.save` | دالة |
| `كلاوديفي_إعداد_لان_يب` | `claudify.config.lan_ip` | دالة |
| `كلاوديفي_إعداد_لوكال_توكين` | `claudify.config.local_token` | دالة |
| `كلاوديفي_إعداد_هوم` | `claudify.config.home` | دالة |
| `كلاوديفي_دايمون_ابي_خطأ` | `claudify.daemon.ApiError` | دالة |
| `كلاوديفي_دايمون_بارس_ينفيت_كود` | `claudify.daemon.parse_invite_code` | دالة |
| `كلاوديفي_دايمون_دايمون` | `claudify.daemon.Daemon` | دالة |
| `كلاوديفي_دايمون_دايمون_إيقاف` | `claudify.daemon.Daemon.stop` | دالة |
| `كلاوديفي_دايمون_دايمون_بدء` | `claudify.daemon.Daemon.start` | دالة |
| `كلاوديفي_دايمون_دايمون_تشالينج` | `claudify.daemon.Daemon.challenge` | دالة |
| `كلاوديفي_دايمون_دايمون_ديليفير` | `claudify.daemon.Daemon.deliver` | دالة |
| `كلاوديفي_دايمون_دايمون_زوج_كونفيرم` | `claudify.daemon.Daemon.pair_confirm` | دالة |
| `كلاوديفي_دايمون_دايمون_زوج_هيلو` | `claudify.daemon.Daemon.pair_hello` | دالة |
| `كلاوديفي_دايمون_دايمون_شغّل_فوريفير` | `claudify.daemon.Daemon.run_forever` | دالة |
| `كلاوديفي_دايمون_دايمون_ل_احذف_بير` | `claudify.daemon.Daemon.l_remove_peer` | دالة |
| `كلاوديفي_دايمون_دايمون_ل_اربط` | `claudify.daemon.Daemon.l_join` | دالة |
| `كلاوديفي_دايمون_دايمون_ل_اقرأ` | `claudify.daemon.Daemon.l_read` | دالة |
| `كلاوديفي_دايمون_دايمون_ل_بيرس` | `claudify.daemon.Daemon.l_peers` | دالة |
| `كلاوديفي_دايمون_دايمون_ل_ثريد` | `claudify.daemon.Daemon.l_thread` | دالة |
| `كلاوديفي_دايمون_دايمون_ل_ريبلي` | `claudify.daemon.Daemon.l_reply` | دالة |
| `كلاوديفي_دايمون_دايمون_ل_ريسولف` | `claudify.daemon.Daemon.l_resolve` | دالة |
| `كلاوديفي_دايمون_دايمون_ل_ستاتوس` | `claudify.daemon.Daemon.l_status` | دالة |
| `كلاوديفي_دايمون_دايمون_ل_سيند` | `claudify.daemon.Daemon.l_send` | دالة |
| `كلاوديفي_دايمون_دايمون_ل_شوتدون` | `claudify.daemon.Daemon.l_shutdown` | دالة |
| `كلاوديفي_دايمون_دايمون_ل_نوتيفي` | `claudify.daemon.Daemon.l_notify` | دالة |
| `كلاوديفي_دايمون_دايمون_ل_ينبوكس` | `claudify.daemon.Daemon.l_inbox` | دالة |
| `كلاوديفي_دايمون_دايمون_ل_ينفيت` | `claudify.daemon.Daemon.l_invite` | دالة |
| `كلاوديفي_دايمون_فاليدات_ميساج` | `claudify.daemon.validate_message` | دالة |
| `كلاوديفي_دايمون_ينفيت` | `claudify.daemon.Invite` | دالة |
| `كلاوديفي_ستور_ستور` | `claudify.store.Store` | دالة |
| `كلاوديفي_ستور_ستور_أضف_اوتجوينج` | `claudify.store.Store.add_outgoing` | دالة |
| `كلاوديفي_ستور_ستور_أضف_بير` | `claudify.store.Store.add_peer` | دالة |
| `كلاوديفي_ستور_ستور_أضف_ينكومينج` | `claudify.store.Store.add_incoming` | دالة |
| `كلاوديفي_ستور_ستور_إعادة_محاولة_نو` | `claudify.store.Store.retry_now` | دالة |
| `كلاوديفي_ستور_ستور_احذف_بير` | `claudify.store.Store.remove_peer` | دالة |
| `كلاوديفي_ستور_ستور_بير` | `claudify.store.Store.peer` | دالة |
| `كلاوديفي_ستور_ستور_بيرس` | `claudify.store.Store.peers` | دالة |
| `كلاوديفي_ستور_ستور_تاوتش_بير` | `claudify.store.Store.touch_peer` | دالة |
| `كلاوديفي_ستور_ستور_ثريد` | `claudify.store.Store.thread` | دالة |
| `كلاوديفي_ستور_ستور_ثريد_ونير` | `claudify.store.Store.thread_owner` | دالة |
| `كلاوديفي_ستور_ستور_جد_بير` | `claudify.store.Store.find_peer` | دالة |
| `كلاوديفي_ستور_ستور_خذ_ونوتيفيد` | `claudify.store.Store.take_unnotified` | دالة |
| `كلاوديفي_ستور_ستور_دوي_اوتبوكس` | `claudify.store.Store.due_outbox` | دالة |
| `كلاوديفي_ستور_ستور_ضبط_ثريد_ستاتوس` | `claudify.store.Store.set_thread_status` | دالة |
| `كلاوديفي_ستور_ستور_مارك_إعادة_محاولة` | `claudify.store.Store.mark_retry` | دالة |
| `كلاوديفي_ستور_ستور_مارك_اقرأ` | `claudify.store.Store.mark_read` | دالة |
| `كلاوديفي_ستور_ستور_مارك_ديليفيريد` | `claudify.store.Store.mark_delivered` | دالة |
| `كلاوديفي_ستور_ستور_ميساج` | `claudify.store.Store.message` | دالة |
| `كلاوديفي_ستور_ستور_ونريد_عدد` | `claudify.store.Store.unread_count` | دالة |
| `كلاوديفي_ستور_ستور_ينبوكس` | `claudify.store.Store.inbox` | دالة |
| `كلاوديفي_ستور_وير_بيلود` | `claudify.store.wire_payload` | دالة |
| `كلاوديفي_كريبتو_ب_64_د` | `claudify.crypto.b64d` | دالة |
| `كلاوديفي_كريبتو_ب_64_ي` | `claudify.crypto.b64e` | دالة |
| `كلاوديفي_كريبتو_تشيك_ماك` | `claudify.crypto.check_mac` | دالة |
| `كلاوديفي_كريبتو_جديد_ينفيت_سيكريت` | `claudify.crypto.new_invite_secret` | دالة |
| `كلاوديفي_كريبتو_زوج_ترانسكريبت` | `claudify.crypto.pair_transcript` | دالة |
| `كلاوديفي_كريبتو_زوج_ماك` | `claudify.crypto.pair_mac` | دالة |
| `كلاوديفي_كريبتو_سيكوريتي_خطأ` | `claudify.crypto.SecurityError` | دالة |
| `كلاوديفي_كريبتو_فيريفي_مفتاح` | `claudify.crypto.verify_key` | دالة |
| `كلاوديفي_كريبتو_فينجيربرينت` | `claudify.crypto.fingerprint` | دالة |
| `كلاوديفي_كريبتو_يدينتيتي` | `claudify.crypto.Identity` | دالة |
| `كلاوديفي_كريبتو_يدينتيتي_افتح` | `claudify.crypto.Identity.open` | دالة |
| `كلاوديفي_كريبتو_يدينتيتي_حمّل_ور_إنشاء` | `claudify.crypto.Identity.load_or_create` | دالة |
| `كلاوديفي_كريبتو_يدينتيتي_سيجن_ريسيبت` | `claudify.crypto.Identity.sign_receipt` | دالة |
| `كلاوديفي_كريبتو_يدينتيتي_سيل` | `claudify.crypto.Identity.seal` | دالة |
| `كلاوديفي_كريبتو_يدينتيتي_فيريفي_ريسيبت` | `claudify.crypto.Identity.verify_receipt` | دالة |
| `كلاوديفي_كلي_بويلد_بارسير` | `claudify.cli.build_parser` | دالة |
| `كلاوديفي_كلي_كمد_إيقاف` | `claudify.cli.cmd_stop` | دالة |
| `كلاوديفي_كلي_كمد_اربط` | `claudify.cli.cmd_join` | دالة |
| `كلاوديفي_كلي_كمد_بدء` | `claudify.cli.cmd_start` | دالة |
| `كلاوديفي_كلي_كمد_بيرس` | `claudify.cli.cmd_peers` | دالة |
| `كلاوديفي_كلي_كمد_ثريد` | `claudify.cli.cmd_thread` | دالة |
| `كلاوديفي_كلي_كمد_دايمون` | `claudify.cli.cmd_daemon` | دالة |
| `كلاوديفي_كلي_كمد_ريبلي` | `claudify.cli.cmd_reply` | دالة |
| `كلاوديفي_كلي_كمد_ستاتوس` | `claudify.cli.cmd_status` | دالة |
| `كلاوديفي_كلي_كمد_سيند` | `claudify.cli.cmd_send` | دالة |
| `كلاوديفي_كلي_كمد_مكب` | `claudify.cli.cmd_mcp` | دالة |
| `كلاوديفي_كلي_كمد_هوك` | `claudify.cli.cmd_hook` | دالة |
| `كلاوديفي_كلي_كمد_ونبير` | `claudify.cli.cmd_unpair` | دالة |
| `كلاوديفي_كلي_كمد_ينبوكس` | `claudify.cli.cmd_inbox` | دالة |
| `كلاوديفي_كلي_كمد_ينفيت` | `claudify.cli.cmd_invite` | دالة |
| `كلاوديفي_كلي_كمد_ينيت` | `claudify.cli.cmd_init` | دالة |
| `كلاوديفي_كلي_مين` | `claudify.cli.main` | دالة |
| `كلاوديفي_كلينت_دايمون_خطأ` | `claudify.client.DaemonError` | دالة |
| `كلاوديفي_كلينت_دايمون_ونافيلابل` | `claudify.client.DaemonUnavailable` | دالة |
| `كلاوديفي_كلينت_كلينت` | `claudify.client.Client` | دالة |
| `كلاوديفي_كلينت_كلينت_احذف_بير` | `claudify.client.Client.remove_peer` | دالة |
| `كلاوديفي_كلينت_كلينت_اربط` | `claudify.client.Client.join` | دالة |
| `كلاوديفي_كلينت_كلينت_بيرس` | `claudify.client.Client.peers` | دالة |
| `كلاوديفي_كلينت_كلينت_ثريد` | `claudify.client.Client.thread` | دالة |
| `كلاوديفي_كلينت_كلينت_ريبلي` | `claudify.client.Client.reply` | دالة |
| `كلاوديفي_كلينت_كلينت_ريسولف` | `claudify.client.Client.resolve` | دالة |
| `كلاوديفي_كلينت_كلينت_ستاتوس` | `claudify.client.Client.status` | دالة |
| `كلاوديفي_كلينت_كلينت_سيند` | `claudify.client.Client.send` | دالة |
| `كلاوديفي_كلينت_كلينت_شوتدون` | `claudify.client.Client.shutdown` | دالة |
| `كلاوديفي_كلينت_كلينت_مارك_اقرأ` | `claudify.client.Client.mark_read` | دالة |
| `كلاوديفي_كلينت_كلينت_نوتيفي` | `claudify.client.Client.notify` | دالة |
| `كلاوديفي_كلينت_كلينت_ينبوكس` | `claudify.client.Client.inbox` | دالة |
| `كلاوديفي_كلينت_كلينت_ينسور_دايمون` | `claudify.client.Client.ensure_daemon` | دالة |
| `كلاوديفي_كلينت_كلينت_ينفيت` | `claudify.client.Client.invite` | دالة |
| `كلاوديفي_مكب_سيرفير_تشيك_ينبوكس` | `claudify.mcp_server.check_inbox` | دالة |
| `كلاوديفي_مكب_سيرفير_جلب_ثريد` | `claudify.mcp_server.get_thread` | دالة |
| `كلاوديفي_مكب_سيرفير_ريبلي` | `claudify.mcp_server.reply` | دالة |
| `كلاوديفي_مكب_سيرفير_ريسولف` | `claudify.mcp_server.resolve` | دالة |
| `كلاوديفي_مكب_سيرفير_سيند` | `claudify.mcp_server.send` | دالة |
| `كلاوديفي_مكب_سيرفير_قائمة_بيرس` | `claudify.mcp_server.list_peers` | دالة |
| `كلاوديفي_مكب_سيرفير_كلينت` | `claudify.mcp_server.client` | دالة |
| `كلاوديفي_مكب_سيرفير_مين` | `claudify.mcp_server.main` | دالة |
| `كلاوديفي_إعداد_افتراضي_LOCAL_PORT` | `claudify.config.DEFAULT_LOCAL_PORT` | ثابت |
| `كلاوديفي_إعداد_افتراضي_PEER_PORT` | `claudify.config.DEFAULT_PEER_PORT` | ثابت |
| `كلاوديفي_دايمون_MAX_BODY` | `claudify.daemon.MAX_BODY` | ثابت |
| `كلاوديفي_دايمون_MAX_REFS` | `claudify.daemon.MAX_REFS` | ثابت |
| `كلاوديفي_دايمون_MAX_REF_LEN` | `claudify.daemon.MAX_REF_LEN` | ثابت |
| `كلاوديفي_دايمون_MAX_تشالينجيس_PER_PEER` | `claudify.daemon.MAX_CHALLENGES_PER_PEER` | ثابت |
| `كلاوديفي_دايمون_MAX_سوبجيكت` | `claudify.daemon.MAX_SUBJECT` | ثابت |
| `كلاوديفي_دايمون_تشالينج_TTL` | `claudify.daemon.CHALLENGE_TTL` | ثابت |
| `كلاوديفي_دايمون_سيرفيك_TYPE` | `claudify.daemon.SERVICE_TYPE` | ثابت |
| `كلاوديفي_دايمون_ينفيت_MAX_هيلوس` | `claudify.daemon.INVITE_MAX_HELLOS` | ثابت |
| `كلاوديفي_ستور_ستشيما` | `claudify.store.SCHEMA` | ثابت |
| `كلاوديفي_كريبتو_PAIR_دومين` | `claudify.crypto.PAIR_DOMAIN` | ثابت |
| `كلاوديفي_كريبتو_ديليفير_دومين` | `claudify.crypto.DELIVER_DOMAIN` | ثابت |
| `كلاوديفي_مكب_سيرفير_ينستروكتيونس` | `claudify.mcp_server.INSTRUCTIONS` | ثابت |
