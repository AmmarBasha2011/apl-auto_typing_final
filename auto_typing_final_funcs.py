"""مولّد تلقائياً — مكتبة auto_typing_final لـ APL.

مكتبة auto_typing_final للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية auto_typing_final، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUTO_TYPING_FINAL_FUNCS = {
    "اوتو_تيبينج_فينال_ترانسفورم_أضف_فينال": "auto_typing_final.transform.AddFinal",
    "اوتو_تيبينج_فينال_ترانسفورم_احذف_فينال": "auto_typing_final.transform.RemoveFinal",
    "اوتو_تيبينج_فينال_ترانسفورم_ريبلاسيمينت": "auto_typing_final.transform.Replacement",
    "اوتو_تيبينج_فينال_ترانسفورم_ماك_ريبلاسيمينتس": "auto_typing_final.transform.make_replacements",
    "اوتو_تيبينج_فينال_ترانسفورم_ماك_ريبلاسيمينتس_نتيجة": "auto_typing_final.transform.MakeReplacementsResult",
    "اوتو_تيبينج_فينال_ترانسفورم_وثير_ديفينيتيون": "auto_typing_final.transform.OtherDefinition",
    "اوتو_تيبينج_فينال_ترانسفورم_يديت": "auto_typing_final.transform.Edit",
    "اوتو_تيبينج_فينال_ترانسفورم_يديتابل_اسيجنمينت_ويث_انوتاتيون": "auto_typing_final.transform.EditableAssignmentWithAnnotation",
    "اوتو_تيبينج_فينال_ترانسفورم_يديتابل_اسيجنمينت_ويثاوت_انوتاتيون": "auto_typing_final.transform.EditableAssignmentWithoutAnnotation",
    "اوتو_تيبينج_فينال_ترانسفورم_يمبورت_إعداد": "auto_typing_final.transform.ImportConfig",
    "اوتو_تيبينج_فينال_فيندير_جد_جلوبال_ديفينيتيونس": "auto_typing_final.finder.find_global_definitions",
    "اوتو_تيبينج_فينال_فيندير_جد_كل_ديفينيتيونس_ين_فونكتيونس": "auto_typing_final.finder.find_all_definitions_in_functions",
    "اوتو_تيبينج_فينال_فيندير_جد_يمبورتس_من_يدينتيفير_ين_سكوب": "auto_typing_final.finder.find_imports_of_identifier_in_scope",
    "اوتو_تيبينج_فينال_فيندير_يمبورتس_نتيجة": "auto_typing_final.finder.ImportsResult",
    "اوتو_تيبينج_فينال_فيندير_يملك_جلوبال_يدينتيفير_ويث_اسم": "auto_typing_final.finder.has_global_identifier_with_name",
    "اوتو_تيبينج_فينال_لسب_بارس_سيتينجس": "auto_typing_final.lsp.parse_settings",
    "اوتو_تيبينج_فينال_لسب_بوبليش_دياجنوستيكس": "auto_typing_final.lsp.publish_diagnostics",
    "اوتو_تيبينج_فينال_لسب_ديد_أغلق": "auto_typing_final.lsp.did_close",
    "اوتو_تيبينج_فينال_لسب_ديد_افتح_ديد_ساف_ديد_تشانج": "auto_typing_final.lsp.did_open_did_save_did_change",
    "اوتو_تيبينج_فينال_لسب_ريسولف_كود_اكتيون": "auto_typing_final.lsp.resolve_code_action",
    "اوتو_تيبينج_فينال_لسب_سجل_ميساج": "auto_typing_final.lsp.log_message",
    "اوتو_تيبينج_فينال_لسب_سيرفيك": "auto_typing_final.lsp.Service",
    "اوتو_تيبينج_فينال_لسب_سيرفيك_تري_فروم_سيتينجس": "auto_typing_final.lsp.Service.try_from_settings",
    "اوتو_تيبينج_فينال_لسب_سيرفيك_ماك_دياجنوستيكس": "auto_typing_final.lsp.Service.make_diagnostics",
    "اوتو_تيبينج_فينال_لسب_سيرفيك_ماك_فيكس_كل_نص_يديتس": "auto_typing_final.lsp.Service.make_fix_all_text_edits",
    "اوتو_تيبينج_فينال_لسب_سيرفيك_مسار_هل_يجنوريد": "auto_typing_final.lsp.Service.path_is_ignored",
    "اوتو_تيبينج_فينال_لسب_فول_كلينت_سيتينجس": "auto_typing_final.lsp.FullClientSettings",
    "اوتو_تيبينج_فينال_لسب_فيكس": "auto_typing_final.lsp.Fix",
    "اوتو_تيبينج_فينال_لسب_كلينت_سيتينجس": "auto_typing_final.lsp.ClientSettings",
    "اوتو_تيبينج_فينال_لسب_كود_اكتيون": "auto_typing_final.lsp.code_action",
    "اوتو_تيبينج_فينال_لسب_كوستوم_لانجواج_سيرفير": "auto_typing_final.lsp.CustomLanguageServer",
    "اوتو_تيبينج_فينال_لسب_ماك_نص_يديت": "auto_typing_final.lsp.make_text_edit",
    "اوتو_تيبينج_فينال_لسب_ماك_يمبورت_نص_يديت": "auto_typing_final.lsp.make_import_text_edit",
    "اوتو_تيبينج_فينال_لسب_مسار_فروم_وري": "auto_typing_final.lsp.path_from_uri",
    "اوتو_تيبينج_فينال_لسب_مين": "auto_typing_final.lsp.main",
    "اوتو_تيبينج_فينال_لسب_وركسباك_ديد_تشانج_كونفيجوراتيون": "auto_typing_final.lsp.workspace_did_change_configuration",
    "اوتو_تيبينج_فينال_لسب_ينيتياليز": "auto_typing_final.lsp.initialize",
    "اوتو_تيبينج_فينال_لسب_ينيتياليزيد": "auto_typing_final.lsp.initialized",
    "اوتو_تيبينج_فينال_مين_ترانسفورم_ملف_كونتينت": "auto_typing_final.main.transform_file_content",
    "اوتو_تيبينج_فينال_مين_جد_ساورك_فيليس_فروم_واحد_مسار": "auto_typing_final.main.find_source_files_from_one_path",
    "اوتو_تيبينج_فينال_مين_جد_كل_ساورك_فيليس": "auto_typing_final.main.find_all_source_files",
    "اوتو_تيبينج_فينال_مين_خذ_بيثون_ساورك_فيليس": "auto_typing_final.main.take_python_source_files",
    "اوتو_تيبينج_فينال_مين_مين": "auto_typing_final.main.main",
}

AUTO_TYPING_FINAL_CONSTS = {
    "اوتو_تيبينج_فينال_فيندير_يجنور_كومينت_TEXT": "auto_typing_final.finder.IGNORE_COMMENT_TEXT",
}

IMPORT_MODULES = ['auto_typing_final', 'auto_typing_final.finder', 'auto_typing_final.lsp', 'auto_typing_final.main', 'auto_typing_final.transform']
IMPORT_CHECK = r"(?<![\w.])(?:auto_typing_final)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUTO_TYPING_FINAL_HELP = [
    "# auto_typing_final - مكتبة auto_typing_final للغة APL",
]

_AUTO_TYPING_FINAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _auto_typing_final_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUTO_TYPING_FINAL_CONSTS:
        return AUTO_TYPING_FINAL_CONSTS[word]
    if word in AUTO_TYPING_FINAL_FUNCS:
        return AUTO_TYPING_FINAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUTO_TYPING_FINAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUTO_TYPING_FINAL_TOKEN.sub(_auto_typing_final_replace, text)
