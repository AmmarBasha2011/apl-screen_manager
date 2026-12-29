Last updated: 2026-12-08

# مكتبة screen_manager للغة APL

مكتبة screen_session_manager للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `screen_session_manager`.

## التثبيت

```
عمار مكتبة تحميل screen_manager
```

أو من داخل مشروعك:

```apl
استورد screen_session_manager
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `screen_session_manager`، فلازم تكون متسطبة:

```
pip install screen-manager
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 23، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سكرين_سيسيون_ماناجير_اجينت_يد_ديتيكتيون_جلب_سكرين_سيسيون_اسم` | `screen_session_manager.agent_id_detection.get_screen_session_name` | دالة |
| `سكرين_سيسيون_ماناجير_اجينت_يد_ديتيكتيون_جلب_سيسيون_كونتيكست` | `screen_session_manager.agent_id_detection.get_session_context` | دالة |
| `سكرين_سيسيون_ماناجير_اجينت_يد_ديتيكتيون_جلب_كل_يدينتيفيرس` | `screen_session_manager.agent_id_detection.get_all_identifiers` | دالة |
| `سكرين_سيسيون_ماناجير_اجينت_يد_ديتيكتيون_جلب_كلاود_اجينت_يد` | `screen_session_manager.agent_id_detection.get_claude_agent_id` | دالة |
| `سكرين_سيسيون_ماناجير_اجينت_يد_ديتيكتيون_ضبط_كلاود_اجينت_يد_ينف` | `screen_session_manager.agent_id_detection.set_claude_agent_id_env` | دالة |
| `سكرين_سيسيون_ماناجير_اجينت_يد_ديتيكتيون_مين` | `screen_session_manager.agent_id_detection.main` | دالة |
| `سكرين_سيسيون_ماناجير_اجينت_يد_ديتيكتيون_هل_ين_تموكس_سيسيون` | `screen_session_manager.agent_id_detection.is_in_tmux_session` | دالة |
| `سكرين_سيسيون_ماناجير_اجينت_يد_ديتيكتيون_هل_ين_سكرين_سيسيون` | `screen_session_manager.agent_id_detection.is_in_screen_session` | دالة |
| `سكرين_سيسيون_ماناجير_برومبت_ديتيكتيون_جلب_برومبت_انتظار_هينت` | `screen_session_manager.prompt_detection.get_prompt_wait_hint` | دالة |
| `سكرين_سيسيون_ماناجير_برومبت_ديتيكتيون_ديتيكت_برومبت_حالة` | `screen_session_manager.prompt_detection.detect_prompt_state` | دالة |
| `سكرين_سيسيون_ماناجير_برومبت_ديتيكتيون_هل_ريدي_فور_ينبوت` | `screen_session_manager.prompt_detection.is_ready_for_input` | دالة |
| `سكرين_سيسيون_ماناجير_كلي_إنشاء_كوماند` | `screen_session_manager.cli.create_command` | دالة |
| `سكرين_سيسيون_ماناجير_كلي_إنشاء_ور_اتاتش_كوماند` | `screen_session_manager.cli.create_or_attach_command` | دالة |
| `سكرين_سيسيون_ماناجير_كلي_اتاتش_كوماند` | `screen_session_manager.cli.attach_command` | دالة |
| `سكرين_سيسيون_ماناجير_كلي_سيرف_كوماند` | `screen_session_manager.cli.serve_command` | دالة |
| `سكرين_سيسيون_ماناجير_كلي_سيند_كوماند_كمد` | `screen_session_manager.cli.send_command_cmd` | دالة |
| `سكرين_سيسيون_ماناجير_كلي_سيند_كوماندس_كمد` | `screen_session_manager.cli.send_commands_cmd` | دالة |
| `سكرين_سيسيون_ماناجير_كلي_سيند_ملف_كمد` | `screen_session_manager.cli.send_file_cmd` | دالة |
| `سكرين_سيسيون_ماناجير_كلي_قائمة_كوماند` | `screen_session_manager.cli.list_command` | دالة |
| `سكرين_سيسيون_ماناجير_كلي_كابتور_كوماند` | `screen_session_manager.cli.capture_command` | دالة |
| `سكرين_سيسيون_ماناجير_كلي_كلينوب_كوماند` | `screen_session_manager.cli.cleanup_command` | دالة |
| `سكرين_سيسيون_ماناجير_كلي_معلومات_كوماند` | `screen_session_manager.cli.info_command` | دالة |
| `سكرين_سيسيون_ماناجير_كلي_مين` | `screen_session_manager.cli.main` | دالة |
