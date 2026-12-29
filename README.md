Last updated: 2026-12-08

# مكتبة deepanalyze للغة APL

مكتبة deepanalyze للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `deepanalyze`.

## التثبيت

```
عمار مكتبة تحميل deepanalyze
```

أو من داخل مشروعك:

```apl
استورد deepanalyze
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `deepanalyze`، فلازم تكون متسطبة:

```
pip install deepanalyze
```

## الكلمات اللي بتضيفها

**101 عنصراً عربياً** (الدوال: 100، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديباناليز_اجينت_برومبت_بويلدير_بويلد_فلم_ميساجيس` | `deepanalyze.agent_prompt_builder.build_vllm_messages` | دالة |
| `ديباناليز_اجينت_برومبت_بويلدير_بويلد_وسير_برومبت` | `deepanalyze.agent_prompt_builder.build_user_prompt` | دالة |
| `ديباناليز_اجينت_برومبت_حمّل_سيستيم_برومبت` | `deepanalyze.agent_prompt.load_system_prompt` | دالة |
| `ديباناليز_اجينت_تاج_بارسير_بارس_تاجيد_سيجمينتس` | `deepanalyze.agent_tag_parser.parse_tagged_segments` | دالة |
| `ديباناليز_اجينت_تاج_بارسير_تاجيد_سيجمينت` | `deepanalyze.agent_tag_parser.TaggedSegment` | دالة |
| `ديباناليز_اجينت_تاج_بارسير_يكستراكت_انسوير_نص` | `deepanalyze.agent_tag_parser.extract_answer_text` | دالة |
| `ديباناليز_اجينت_تاج_بارسير_يكستراكت_كود` | `deepanalyze.agent_tag_parser.extract_code` | دالة |
| `ديباناليز_اجينت_تسجيل_جلب_ديباناليز_لوجير` | `deepanalyze.agent_logging.get_deepanalyze_logger` | دالة |
| `ديباناليز_اجينت_سيتينجس_ديب_اناليز_اجينت_سيتينجس` | `deepanalyze.agent_settings.DeepAnalyzeAgentSettings` | دالة |
| `ديباناليز_اجينت_سيسيون_ستور_جلب_سيسيون_ستور` | `deepanalyze.agent_session_store.get_session_store` | دالة |
| `ديباناليز_اجينت_سيسيون_ستور_سيسيون_حالة` | `deepanalyze.agent_session_store.SessionState` | دالة |
| `ديباناليز_اجينت_سيسيون_ستور_ين_ميموري_سيسيون_ستور` | `deepanalyze.agent_session_store.InMemorySessionStore` | دالة |
| `ديباناليز_اجينت_سيسيون_ستور_ين_ميموري_سيسيون_ستور_جلب` | `deepanalyze.agent_session_store.InMemorySessionStore.get` | دالة |
| `ديباناليز_اجينت_سيسيون_ستور_ين_ميموري_سيسيون_ستور_جلب_ور_إنشاء` | `deepanalyze.agent_session_store.InMemorySessionStore.get_or_create` | دالة |
| `ديباناليز_اجينت_سيسيون_ستور_ين_ميموري_سيسيون_ستور_ريسيت` | `deepanalyze.agent_session_store.InMemorySessionStore.reset` | دالة |
| `ديباناليز_اجينت_سيكريت_ستور_ابي_مفتاح_ستاتوس` | `deepanalyze.agent_secret_store.ApiKeyStatus` | دالة |
| `ديباناليز_اجينت_سيكريت_ستور_ابي_مفتاح_ستاتوس_إلى_بوبليك_قاموس` | `deepanalyze.agent_secret_store.ApiKeyStatus.to_public_dict` | دالة |
| `ديباناليز_اجينت_سيكريت_ستور_جلب_ابي_مفتاح` | `deepanalyze.agent_secret_store.get_api_key` | دالة |
| `ديباناليز_اجينت_سيكريت_ستور_جلب_ابي_مفتاح_ستاتوس` | `deepanalyze.agent_secret_store.get_api_key_status` | دالة |
| `ديباناليز_اجينت_سيكريت_ستور_ضبط_اند_فاليدات_ابي_مفتاح` | `deepanalyze.agent_secret_store.set_and_validate_api_key` | دالة |
| `ديباناليز_اجينت_فرونتيند_وبس_بويلد_فرونتيند_وبس_فروم_سيجمينتس` | `deepanalyze.agent_frontend_ops.build_frontend_ops_from_segments` | دالة |
| `ديباناليز_اجينت_فرونتيند_وبس_نوتيبوك_باثس` | `deepanalyze.agent_frontend_ops.NotebookPaths` | دالة |
| `ديباناليز_اجينت_فلم_كلينت_تشات_كومبليتيونس` | `deepanalyze.agent_vllm_client.chat_completions` | دالة |
| `ديباناليز_اجينت_فلم_كلينت_تشات_كومبليتيونس_تدفق` | `deepanalyze.agent_vllm_client.chat_completions_stream` | دالة |
| `ديباناليز_اجينت_فلم_كلينت_فلم_تشات_ريسبونس` | `deepanalyze.agent_vllm_client.VllmChatResponse` | دالة |
| `ديباناليز_اجينت_لم_جاتيوي_تشات_ريسبونس` | `deepanalyze.agent_llm_gateway.ChatResponse` | دالة |
| `ديباناليز_اجينت_لم_جاتيوي_تشات_كومبليتيونس` | `deepanalyze.agent_llm_gateway.chat_completions` | دالة |
| `ديباناليز_اجينت_لم_جاتيوي_تشات_كومبليتيونس_تدفق` | `deepanalyze.agent_llm_gateway.chat_completions_stream` | دالة |
| `ديباناليز_اجينت_موديل_ستور_جلب_موديل_وفيريد` | `deepanalyze.agent_model_store.get_model_override` | دالة |
| `ديباناليز_اجينت_موديل_ستور_جينيرات_كوستوم_موديل_يد` | `deepanalyze.agent_model_store.generate_custom_model_id` | دالة |
| `ديباناليز_اجينت_موديل_ستور_حمّل_موديلس_ستور` | `deepanalyze.agent_model_store.load_models_store` | دالة |
| `ديباناليز_اجينت_موديل_ستور_ساف_موديلس_ستور` | `deepanalyze.agent_model_store.save_models_store` | دالة |
| `ديباناليز_اجينت_موديل_ستور_قائمة_موديل_وفيريديس` | `deepanalyze.agent_model_store.list_model_overrides` | دالة |
| `ديباناليز_اجينت_موديل_ستور_وبسيرت_موديل` | `deepanalyze.agent_model_store.upsert_model` | دالة |
| `ديباناليز_اجينت_وبيني_كومبات_كلينت_افتح_AI_كومبات_تشات_ريسبونس` | `deepanalyze.agent_openai_compat_client.OpenAICompatChatResponse` | دالة |
| `ديباناليز_اجينت_وبيني_كومبات_كلينت_تشات_كومبليتيونس` | `deepanalyze.agent_openai_compat_client.chat_completions` | دالة |
| `ديباناليز_اجينت_وبيني_كومبات_كلينت_تشات_كومبليتيونس_تدفق` | `deepanalyze.agent_openai_compat_client.chat_completions_stream` | دالة |
| `ديباناليز_اجينت_وبيني_كومبات_كلينت_فاليدات_ابي_مفتاح` | `deepanalyze.agent_openai_compat_client.validate_api_key` | دالة |
| `ديباناليز_اجينت_ورتشيستراتور_سكراتش_كود_سنابشوت` | `deepanalyze.agent_orchestrator.ScratchCodeSnapshot` | دالة |
| `ديباناليز_اجينت_ورتشيستراتور_هاندل_فيدباك` | `deepanalyze.agent_orchestrator.handle_feedback` | دالة |
| `ديباناليز_اجينت_ورتشيستراتور_هاندل_وسير_ميساج` | `deepanalyze.agent_orchestrator.handle_user_message` | دالة |
| `ديباناليز_اجينت_وركسباك_سكانير_بويلد_بيانات_بلوك` | `deepanalyze.agent_workspace_scanner.build_data_block` | دالة |
| `ديباناليز_اجينت_وركسباك_سكانير_قائمة_وركسباك_فيليس` | `deepanalyze.agent_workspace_scanner.list_workspace_files` | دالة |
| `ديباناليز_اجينت_وركسباك_سكانير_وركسباك_ملف_ينتري` | `deepanalyze.agent_workspace_scanner.WorkspaceFileEntry` | دالة |
| `ديباناليز_اجينت_وركسباك_سكانير_وركسباك_ملف_ينتري_حجم_نص` | `deepanalyze.agent_workspace_scanner.WorkspaceFileEntry.size_str` | دالة |
| `ديباناليز_حمّل_جوبيتير_سيرفير_يكستينسيون` | `deepanalyze.load_jupyter_server_extension` | دالة |
| `ديباناليز_ستور_دير_بريماري_مسار` | `deepanalyze.store_dir.primary_path` | دالة |
| `ديباناليز_ستور_دير_تشوس_اقرأ_مسار` | `deepanalyze.store_dir.choose_read_path` | دالة |
| `ديباناليز_ستور_دير_ستور_دير` | `deepanalyze.store_dir.store_dir` | دالة |
| `ديباناليز_ستور_دير_ضبط_ستور_دير` | `deepanalyze.store_dir.set_store_dir` | دالة |
| `ديباناليز_ستور_دير_ليجاسي_مسار` | `deepanalyze.store_dir.legacy_path` | دالة |
| `ديباناليز_ستور_دير_ليجاسي_هوم_ستور_دير` | `deepanalyze.store_dir.legacy_home_store_dir` | دالة |
| `ديباناليز_موديل_ريجيستري_جلب_افتراضي_موديل_يد` | `deepanalyze.model_registry.get_default_model_id` | دالة |
| `ديباناليز_موديل_ريجيستري_حمّل_موديل_سبيكس` | `deepanalyze.model_registry.load_model_specs` | دالة |
| `ديباناليز_موديل_ريجيستري_ريسولف_موديل_سبيك` | `deepanalyze.model_registry.resolve_model_spec` | دالة |
| `ديباناليز_موديل_ريجيستري_موديل_سبيك` | `deepanalyze.model_registry.ModelSpec` | دالة |
| `ديباناليز_موديل_ريجيستري_موديل_سبيك_إلى_بوبليك_قاموس` | `deepanalyze.model_registry.ModelSpec.to_public_dict` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_أدرج_سيل` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.insert_cell` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_إلى_هيلب_نص` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.to_help_text` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_إنشاء_نوتيبوك` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.create_notebook` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_احذف_سيل` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.delete_cell` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_اكتيف_كونتيكست` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.active_context` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_جلب_سيل` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.get_cell` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_جلب_ور_بدء_كيرنيل` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.get_or_start_kernel` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_حدّث_سيل_ساورك` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.update_cell_source` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_حمّل_نوتيبوك` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.load_notebook` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_ريسولف_وركسباسيس_روت` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.resolve_workspaces_root` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_ساف_نوتيبوك` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.save_notebook` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_شغّل_سيل` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.run_cell` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_شوتدون_كيرنيل` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.shutdown_kernel` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_ضبط_اكتيف_كونتيكست` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.set_active_context` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_قائمة_سيلس` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.list_cells` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_نوتيبوك_مسار` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.notebook_path` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_هاندل_وب` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.handle_op` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_وركسباك_دير` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.workspace_dir` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_وركسباك_دير_اسينك` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.workspace_dir_async` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_يكسيكوت_كود` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.execute_code` | دالة |
| `ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_ينسور_ديريكتوري` | `deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.ensure_directory` | دالة |
| `ديباناليز_نوتيبوك_تولس_يكسيكوتيون_نتيجة` | `deepanalyze.notebook_tools.ExecutionResult` | دالة |
| `ديباناليز_هاندليرس_تشات_تدفق_هاندلير` | `deepanalyze.handlers.ChatStreamHandler` | دالة |
| `ديباناليز_هاندليرس_تشات_تدفق_هاندلير_بوست` | `deepanalyze.handlers.ChatStreamHandler.post` | دالة |
| `ديباناليز_هاندليرس_تشات_هاندلير` | `deepanalyze.handlers.ChatHandler` | دالة |
| `ديباناليز_هاندليرس_تشات_هاندلير_بوست` | `deepanalyze.handlers.ChatHandler.post` | دالة |
| `ديباناليز_هاندليرس_سيل_ريوريت_تدفق_هاندلير` | `deepanalyze.handlers.CellRewriteStreamHandler` | دالة |
| `ديباناليز_هاندليرس_سيل_ريوريت_تدفق_هاندلير_بوست` | `deepanalyze.handlers.CellRewriteStreamHandler.post` | دالة |
| `ديباناليز_هاندليرس_سيل_ريوريت_هاندلير` | `deepanalyze.handlers.CellRewriteHandler` | دالة |
| `ديباناليز_هاندليرس_سيل_ريوريت_هاندلير_بوست` | `deepanalyze.handlers.CellRewriteHandler.post` | دالة |
| `ديباناليز_هاندليرس_فرونتيند_سجل_هاندلير` | `deepanalyze.handlers.FrontendLogHandler` | دالة |
| `ديباناليز_هاندليرس_فرونتيند_سجل_هاندلير_بوست` | `deepanalyze.handlers.FrontendLogHandler.post` | دالة |
| `ديباناليز_هاندليرس_فيدباك_تدفق_هاندلير` | `deepanalyze.handlers.FeedbackStreamHandler` | دالة |
| `ديباناليز_هاندليرس_فيدباك_تدفق_هاندلير_بوست` | `deepanalyze.handlers.FeedbackStreamHandler.post` | دالة |
| `ديباناليز_هاندليرس_فيدباك_هاندلير` | `deepanalyze.handlers.FeedbackHandler` | دالة |
| `ديباناليز_هاندليرس_فيدباك_هاندلير_بوست` | `deepanalyze.handlers.FeedbackHandler.post` | دالة |
| `ديباناليز_هاندليرس_موديل_ابي_مفتاح_هاندلير` | `deepanalyze.handlers.ModelApiKeyHandler` | دالة |
| `ديباناليز_هاندليرس_موديل_ابي_مفتاح_هاندلير_بوست` | `deepanalyze.handlers.ModelApiKeyHandler.post` | دالة |
| `ديباناليز_هاندليرس_موديل_وبسيرت_هاندلير` | `deepanalyze.handlers.ModelUpsertHandler` | دالة |
| `ديباناليز_هاندليرس_موديل_وبسيرت_هاندلير_بوست` | `deepanalyze.handlers.ModelUpsertHandler.post` | دالة |
| `ديباناليز_هاندليرس_موديلس_هاندلير` | `deepanalyze.handlers.ModelsHandler` | دالة |
| `ديباناليز_هاندليرس_موديلس_هاندلير_جلب` | `deepanalyze.handlers.ModelsHandler.get` | دالة |
| `ديباناليز_اجينت_برومبت_افتراضي_ديباناليز_8B_سيستيم_برومبت` | `deepanalyze.agent_prompt.DEFAULT_DEEPANALYZE_8B_SYSTEM_PROMPT` | ثابت |
