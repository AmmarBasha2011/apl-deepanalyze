"""مولّد تلقائياً — مكتبة deepanalyze لـ APL.

مكتبة deepanalyze للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية deepanalyze، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEEPANALYZE_FUNCS = {
    "ديباناليز_اجينت_برومبت_بويلدير_بويلد_فلم_ميساجيس": "deepanalyze.agent_prompt_builder.build_vllm_messages",
    "ديباناليز_اجينت_برومبت_بويلدير_بويلد_وسير_برومبت": "deepanalyze.agent_prompt_builder.build_user_prompt",
    "ديباناليز_اجينت_برومبت_حمّل_سيستيم_برومبت": "deepanalyze.agent_prompt.load_system_prompt",
    "ديباناليز_اجينت_تاج_بارسير_بارس_تاجيد_سيجمينتس": "deepanalyze.agent_tag_parser.parse_tagged_segments",
    "ديباناليز_اجينت_تاج_بارسير_تاجيد_سيجمينت": "deepanalyze.agent_tag_parser.TaggedSegment",
    "ديباناليز_اجينت_تاج_بارسير_يكستراكت_انسوير_نص": "deepanalyze.agent_tag_parser.extract_answer_text",
    "ديباناليز_اجينت_تاج_بارسير_يكستراكت_كود": "deepanalyze.agent_tag_parser.extract_code",
    "ديباناليز_اجينت_تسجيل_جلب_ديباناليز_لوجير": "deepanalyze.agent_logging.get_deepanalyze_logger",
    "ديباناليز_اجينت_سيتينجس_ديب_اناليز_اجينت_سيتينجس": "deepanalyze.agent_settings.DeepAnalyzeAgentSettings",
    "ديباناليز_اجينت_سيسيون_ستور_جلب_سيسيون_ستور": "deepanalyze.agent_session_store.get_session_store",
    "ديباناليز_اجينت_سيسيون_ستور_سيسيون_حالة": "deepanalyze.agent_session_store.SessionState",
    "ديباناليز_اجينت_سيسيون_ستور_ين_ميموري_سيسيون_ستور": "deepanalyze.agent_session_store.InMemorySessionStore",
    "ديباناليز_اجينت_سيسيون_ستور_ين_ميموري_سيسيون_ستور_جلب": "deepanalyze.agent_session_store.InMemorySessionStore.get",
    "ديباناليز_اجينت_سيسيون_ستور_ين_ميموري_سيسيون_ستور_جلب_ور_إنشاء": "deepanalyze.agent_session_store.InMemorySessionStore.get_or_create",
    "ديباناليز_اجينت_سيسيون_ستور_ين_ميموري_سيسيون_ستور_ريسيت": "deepanalyze.agent_session_store.InMemorySessionStore.reset",
    "ديباناليز_اجينت_سيكريت_ستور_ابي_مفتاح_ستاتوس": "deepanalyze.agent_secret_store.ApiKeyStatus",
    "ديباناليز_اجينت_سيكريت_ستور_ابي_مفتاح_ستاتوس_إلى_بوبليك_قاموس": "deepanalyze.agent_secret_store.ApiKeyStatus.to_public_dict",
    "ديباناليز_اجينت_سيكريت_ستور_جلب_ابي_مفتاح": "deepanalyze.agent_secret_store.get_api_key",
    "ديباناليز_اجينت_سيكريت_ستور_جلب_ابي_مفتاح_ستاتوس": "deepanalyze.agent_secret_store.get_api_key_status",
    "ديباناليز_اجينت_سيكريت_ستور_ضبط_اند_فاليدات_ابي_مفتاح": "deepanalyze.agent_secret_store.set_and_validate_api_key",
    "ديباناليز_اجينت_فرونتيند_وبس_بويلد_فرونتيند_وبس_فروم_سيجمينتس": "deepanalyze.agent_frontend_ops.build_frontend_ops_from_segments",
    "ديباناليز_اجينت_فرونتيند_وبس_نوتيبوك_باثس": "deepanalyze.agent_frontend_ops.NotebookPaths",
    "ديباناليز_اجينت_فلم_كلينت_تشات_كومبليتيونس": "deepanalyze.agent_vllm_client.chat_completions",
    "ديباناليز_اجينت_فلم_كلينت_تشات_كومبليتيونس_تدفق": "deepanalyze.agent_vllm_client.chat_completions_stream",
    "ديباناليز_اجينت_فلم_كلينت_فلم_تشات_ريسبونس": "deepanalyze.agent_vllm_client.VllmChatResponse",
    "ديباناليز_اجينت_لم_جاتيوي_تشات_ريسبونس": "deepanalyze.agent_llm_gateway.ChatResponse",
    "ديباناليز_اجينت_لم_جاتيوي_تشات_كومبليتيونس": "deepanalyze.agent_llm_gateway.chat_completions",
    "ديباناليز_اجينت_لم_جاتيوي_تشات_كومبليتيونس_تدفق": "deepanalyze.agent_llm_gateway.chat_completions_stream",
    "ديباناليز_اجينت_موديل_ستور_جلب_موديل_وفيريد": "deepanalyze.agent_model_store.get_model_override",
    "ديباناليز_اجينت_موديل_ستور_جينيرات_كوستوم_موديل_يد": "deepanalyze.agent_model_store.generate_custom_model_id",
    "ديباناليز_اجينت_موديل_ستور_حمّل_موديلس_ستور": "deepanalyze.agent_model_store.load_models_store",
    "ديباناليز_اجينت_موديل_ستور_ساف_موديلس_ستور": "deepanalyze.agent_model_store.save_models_store",
    "ديباناليز_اجينت_موديل_ستور_قائمة_موديل_وفيريديس": "deepanalyze.agent_model_store.list_model_overrides",
    "ديباناليز_اجينت_موديل_ستور_وبسيرت_موديل": "deepanalyze.agent_model_store.upsert_model",
    "ديباناليز_اجينت_وبيني_كومبات_كلينت_افتح_AI_كومبات_تشات_ريسبونس": "deepanalyze.agent_openai_compat_client.OpenAICompatChatResponse",
    "ديباناليز_اجينت_وبيني_كومبات_كلينت_تشات_كومبليتيونس": "deepanalyze.agent_openai_compat_client.chat_completions",
    "ديباناليز_اجينت_وبيني_كومبات_كلينت_تشات_كومبليتيونس_تدفق": "deepanalyze.agent_openai_compat_client.chat_completions_stream",
    "ديباناليز_اجينت_وبيني_كومبات_كلينت_فاليدات_ابي_مفتاح": "deepanalyze.agent_openai_compat_client.validate_api_key",
    "ديباناليز_اجينت_ورتشيستراتور_سكراتش_كود_سنابشوت": "deepanalyze.agent_orchestrator.ScratchCodeSnapshot",
    "ديباناليز_اجينت_ورتشيستراتور_هاندل_فيدباك": "deepanalyze.agent_orchestrator.handle_feedback",
    "ديباناليز_اجينت_ورتشيستراتور_هاندل_وسير_ميساج": "deepanalyze.agent_orchestrator.handle_user_message",
    "ديباناليز_اجينت_وركسباك_سكانير_بويلد_بيانات_بلوك": "deepanalyze.agent_workspace_scanner.build_data_block",
    "ديباناليز_اجينت_وركسباك_سكانير_قائمة_وركسباك_فيليس": "deepanalyze.agent_workspace_scanner.list_workspace_files",
    "ديباناليز_اجينت_وركسباك_سكانير_وركسباك_ملف_ينتري": "deepanalyze.agent_workspace_scanner.WorkspaceFileEntry",
    "ديباناليز_اجينت_وركسباك_سكانير_وركسباك_ملف_ينتري_حجم_نص": "deepanalyze.agent_workspace_scanner.WorkspaceFileEntry.size_str",
    "ديباناليز_حمّل_جوبيتير_سيرفير_يكستينسيون": "deepanalyze.load_jupyter_server_extension",
    "ديباناليز_ستور_دير_بريماري_مسار": "deepanalyze.store_dir.primary_path",
    "ديباناليز_ستور_دير_تشوس_اقرأ_مسار": "deepanalyze.store_dir.choose_read_path",
    "ديباناليز_ستور_دير_ستور_دير": "deepanalyze.store_dir.store_dir",
    "ديباناليز_ستور_دير_ضبط_ستور_دير": "deepanalyze.store_dir.set_store_dir",
    "ديباناليز_ستور_دير_ليجاسي_مسار": "deepanalyze.store_dir.legacy_path",
    "ديباناليز_ستور_دير_ليجاسي_هوم_ستور_دير": "deepanalyze.store_dir.legacy_home_store_dir",
    "ديباناليز_موديل_ريجيستري_جلب_افتراضي_موديل_يد": "deepanalyze.model_registry.get_default_model_id",
    "ديباناليز_موديل_ريجيستري_حمّل_موديل_سبيكس": "deepanalyze.model_registry.load_model_specs",
    "ديباناليز_موديل_ريجيستري_ريسولف_موديل_سبيك": "deepanalyze.model_registry.resolve_model_spec",
    "ديباناليز_موديل_ريجيستري_موديل_سبيك": "deepanalyze.model_registry.ModelSpec",
    "ديباناليز_موديل_ريجيستري_موديل_سبيك_إلى_بوبليك_قاموس": "deepanalyze.model_registry.ModelSpec.to_public_dict",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_أدرج_سيل": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.insert_cell",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_إلى_هيلب_نص": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.to_help_text",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_إنشاء_نوتيبوك": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.create_notebook",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_احذف_سيل": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.delete_cell",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_اكتيف_كونتيكست": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.active_context",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_جلب_سيل": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.get_cell",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_جلب_ور_بدء_كيرنيل": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.get_or_start_kernel",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_حدّث_سيل_ساورك": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.update_cell_source",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_حمّل_نوتيبوك": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.load_notebook",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_ريسولف_وركسباسيس_روت": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.resolve_workspaces_root",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_ساف_نوتيبوك": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.save_notebook",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_شغّل_سيل": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.run_cell",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_شوتدون_كيرنيل": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.shutdown_kernel",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_ضبط_اكتيف_كونتيكست": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.set_active_context",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_قائمة_سيلس": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.list_cells",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_نوتيبوك_مسار": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.notebook_path",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_هاندل_وب": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.handle_op",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_وركسباك_دير": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.workspace_dir",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_وركسباك_دير_اسينك": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.workspace_dir_async",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_يكسيكوت_كود": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.execute_code",
    "ديباناليز_نوتيبوك_تولس_ديب_اناليز_نوتيبوك_تول_ينسور_ديريكتوري": "deepanalyze.notebook_tools.DeepAnalyzeNotebookTool.ensure_directory",
    "ديباناليز_نوتيبوك_تولس_يكسيكوتيون_نتيجة": "deepanalyze.notebook_tools.ExecutionResult",
    "ديباناليز_هاندليرس_تشات_تدفق_هاندلير": "deepanalyze.handlers.ChatStreamHandler",
    "ديباناليز_هاندليرس_تشات_تدفق_هاندلير_بوست": "deepanalyze.handlers.ChatStreamHandler.post",
    "ديباناليز_هاندليرس_تشات_هاندلير": "deepanalyze.handlers.ChatHandler",
    "ديباناليز_هاندليرس_تشات_هاندلير_بوست": "deepanalyze.handlers.ChatHandler.post",
    "ديباناليز_هاندليرس_سيل_ريوريت_تدفق_هاندلير": "deepanalyze.handlers.CellRewriteStreamHandler",
    "ديباناليز_هاندليرس_سيل_ريوريت_تدفق_هاندلير_بوست": "deepanalyze.handlers.CellRewriteStreamHandler.post",
    "ديباناليز_هاندليرس_سيل_ريوريت_هاندلير": "deepanalyze.handlers.CellRewriteHandler",
    "ديباناليز_هاندليرس_سيل_ريوريت_هاندلير_بوست": "deepanalyze.handlers.CellRewriteHandler.post",
    "ديباناليز_هاندليرس_فرونتيند_سجل_هاندلير": "deepanalyze.handlers.FrontendLogHandler",
    "ديباناليز_هاندليرس_فرونتيند_سجل_هاندلير_بوست": "deepanalyze.handlers.FrontendLogHandler.post",
    "ديباناليز_هاندليرس_فيدباك_تدفق_هاندلير": "deepanalyze.handlers.FeedbackStreamHandler",
    "ديباناليز_هاندليرس_فيدباك_تدفق_هاندلير_بوست": "deepanalyze.handlers.FeedbackStreamHandler.post",
    "ديباناليز_هاندليرس_فيدباك_هاندلير": "deepanalyze.handlers.FeedbackHandler",
    "ديباناليز_هاندليرس_فيدباك_هاندلير_بوست": "deepanalyze.handlers.FeedbackHandler.post",
    "ديباناليز_هاندليرس_موديل_ابي_مفتاح_هاندلير": "deepanalyze.handlers.ModelApiKeyHandler",
    "ديباناليز_هاندليرس_موديل_ابي_مفتاح_هاندلير_بوست": "deepanalyze.handlers.ModelApiKeyHandler.post",
    "ديباناليز_هاندليرس_موديل_وبسيرت_هاندلير": "deepanalyze.handlers.ModelUpsertHandler",
    "ديباناليز_هاندليرس_موديل_وبسيرت_هاندلير_بوست": "deepanalyze.handlers.ModelUpsertHandler.post",
    "ديباناليز_هاندليرس_موديلس_هاندلير": "deepanalyze.handlers.ModelsHandler",
    "ديباناليز_هاندليرس_موديلس_هاندلير_جلب": "deepanalyze.handlers.ModelsHandler.get",
}

DEEPANALYZE_CONSTS = {
    "ديباناليز_اجينت_برومبت_افتراضي_ديباناليز_8B_سيستيم_برومبت": "deepanalyze.agent_prompt.DEFAULT_DEEPANALYZE_8B_SYSTEM_PROMPT",
}

IMPORT_MODULES = ['deepanalyze', 'deepanalyze.agent_frontend_ops', 'deepanalyze.agent_llm_gateway', 'deepanalyze.agent_logging', 'deepanalyze.agent_model_store', 'deepanalyze.agent_openai_compat_client', 'deepanalyze.agent_orchestrator', 'deepanalyze.agent_prompt', 'deepanalyze.agent_prompt_builder', 'deepanalyze.agent_secret_store', 'deepanalyze.agent_session_store', 'deepanalyze.agent_settings', 'deepanalyze.agent_tag_parser', 'deepanalyze.agent_vllm_client', 'deepanalyze.agent_workspace_scanner', 'deepanalyze.handlers', 'deepanalyze.model_registry', 'deepanalyze.notebook_tools', 'deepanalyze.store_dir']
IMPORT_CHECK = r"(?<![\w.])(?:deepanalyze)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEEPANALYZE_HELP = [
    "# deepanalyze - مكتبة deepanalyze للغة APL",
]

_DEEPANALYZE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _deepanalyze_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEEPANALYZE_CONSTS:
        return DEEPANALYZE_CONSTS[word]
    if word in DEEPANALYZE_FUNCS:
        return DEEPANALYZE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEEPANALYZE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEEPANALYZE_TOKEN.sub(_deepanalyze_replace, text)
