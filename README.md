# مكتبة auto_typing_final للغة APL

مكتبة auto_typing_final للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `auto_typing_final`.

## التثبيت

```
عمار مكتبة تحميل auto_typing_final
```

أو من داخل مشروعك:

```apl
استورد auto_typing_final
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `auto_typing_final`، فلازم تكون متسطبة:

```
pip install auto-typing-final
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 43، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اوتو_تيبينج_فينال_ترانسفورم_أضف_فينال` | `auto_typing_final.transform.AddFinal` | دالة |
| `اوتو_تيبينج_فينال_ترانسفورم_احذف_فينال` | `auto_typing_final.transform.RemoveFinal` | دالة |
| `اوتو_تيبينج_فينال_ترانسفورم_ريبلاسيمينت` | `auto_typing_final.transform.Replacement` | دالة |
| `اوتو_تيبينج_فينال_ترانسفورم_ماك_ريبلاسيمينتس` | `auto_typing_final.transform.make_replacements` | دالة |
| `اوتو_تيبينج_فينال_ترانسفورم_ماك_ريبلاسيمينتس_نتيجة` | `auto_typing_final.transform.MakeReplacementsResult` | دالة |
| `اوتو_تيبينج_فينال_ترانسفورم_وثير_ديفينيتيون` | `auto_typing_final.transform.OtherDefinition` | دالة |
| `اوتو_تيبينج_فينال_ترانسفورم_يديت` | `auto_typing_final.transform.Edit` | دالة |
| `اوتو_تيبينج_فينال_ترانسفورم_يديتابل_اسيجنمينت_ويث_انوتاتيون` | `auto_typing_final.transform.EditableAssignmentWithAnnotation` | دالة |
| `اوتو_تيبينج_فينال_ترانسفورم_يديتابل_اسيجنمينت_ويثاوت_انوتاتيون` | `auto_typing_final.transform.EditableAssignmentWithoutAnnotation` | دالة |
| `اوتو_تيبينج_فينال_ترانسفورم_يمبورت_إعداد` | `auto_typing_final.transform.ImportConfig` | دالة |
| `اوتو_تيبينج_فينال_فيندير_جد_جلوبال_ديفينيتيونس` | `auto_typing_final.finder.find_global_definitions` | دالة |
| `اوتو_تيبينج_فينال_فيندير_جد_كل_ديفينيتيونس_ين_فونكتيونس` | `auto_typing_final.finder.find_all_definitions_in_functions` | دالة |
| `اوتو_تيبينج_فينال_فيندير_جد_يمبورتس_من_يدينتيفير_ين_سكوب` | `auto_typing_final.finder.find_imports_of_identifier_in_scope` | دالة |
| `اوتو_تيبينج_فينال_فيندير_يمبورتس_نتيجة` | `auto_typing_final.finder.ImportsResult` | دالة |
| `اوتو_تيبينج_فينال_فيندير_يملك_جلوبال_يدينتيفير_ويث_اسم` | `auto_typing_final.finder.has_global_identifier_with_name` | دالة |
| `اوتو_تيبينج_فينال_لسب_بارس_سيتينجس` | `auto_typing_final.lsp.parse_settings` | دالة |
| `اوتو_تيبينج_فينال_لسب_بوبليش_دياجنوستيكس` | `auto_typing_final.lsp.publish_diagnostics` | دالة |
| `اوتو_تيبينج_فينال_لسب_ديد_أغلق` | `auto_typing_final.lsp.did_close` | دالة |
| `اوتو_تيبينج_فينال_لسب_ديد_افتح_ديد_ساف_ديد_تشانج` | `auto_typing_final.lsp.did_open_did_save_did_change` | دالة |
| `اوتو_تيبينج_فينال_لسب_ريسولف_كود_اكتيون` | `auto_typing_final.lsp.resolve_code_action` | دالة |
| `اوتو_تيبينج_فينال_لسب_سجل_ميساج` | `auto_typing_final.lsp.log_message` | دالة |
| `اوتو_تيبينج_فينال_لسب_سيرفيك` | `auto_typing_final.lsp.Service` | دالة |
| `اوتو_تيبينج_فينال_لسب_سيرفيك_تري_فروم_سيتينجس` | `auto_typing_final.lsp.Service.try_from_settings` | دالة |
| `اوتو_تيبينج_فينال_لسب_سيرفيك_ماك_دياجنوستيكس` | `auto_typing_final.lsp.Service.make_diagnostics` | دالة |
| `اوتو_تيبينج_فينال_لسب_سيرفيك_ماك_فيكس_كل_نص_يديتس` | `auto_typing_final.lsp.Service.make_fix_all_text_edits` | دالة |
| `اوتو_تيبينج_فينال_لسب_سيرفيك_مسار_هل_يجنوريد` | `auto_typing_final.lsp.Service.path_is_ignored` | دالة |
| `اوتو_تيبينج_فينال_لسب_فول_كلينت_سيتينجس` | `auto_typing_final.lsp.FullClientSettings` | دالة |
| `اوتو_تيبينج_فينال_لسب_فيكس` | `auto_typing_final.lsp.Fix` | دالة |
| `اوتو_تيبينج_فينال_لسب_كلينت_سيتينجس` | `auto_typing_final.lsp.ClientSettings` | دالة |
| `اوتو_تيبينج_فينال_لسب_كود_اكتيون` | `auto_typing_final.lsp.code_action` | دالة |
| `اوتو_تيبينج_فينال_لسب_كوستوم_لانجواج_سيرفير` | `auto_typing_final.lsp.CustomLanguageServer` | دالة |
| `اوتو_تيبينج_فينال_لسب_ماك_نص_يديت` | `auto_typing_final.lsp.make_text_edit` | دالة |
| `اوتو_تيبينج_فينال_لسب_ماك_يمبورت_نص_يديت` | `auto_typing_final.lsp.make_import_text_edit` | دالة |
| `اوتو_تيبينج_فينال_لسب_مسار_فروم_وري` | `auto_typing_final.lsp.path_from_uri` | دالة |
| `اوتو_تيبينج_فينال_لسب_مين` | `auto_typing_final.lsp.main` | دالة |
| `اوتو_تيبينج_فينال_لسب_وركسباك_ديد_تشانج_كونفيجوراتيون` | `auto_typing_final.lsp.workspace_did_change_configuration` | دالة |
| `اوتو_تيبينج_فينال_لسب_ينيتياليز` | `auto_typing_final.lsp.initialize` | دالة |
| `اوتو_تيبينج_فينال_لسب_ينيتياليزيد` | `auto_typing_final.lsp.initialized` | دالة |
| `اوتو_تيبينج_فينال_مين_ترانسفورم_ملف_كونتينت` | `auto_typing_final.main.transform_file_content` | دالة |
| `اوتو_تيبينج_فينال_مين_جد_ساورك_فيليس_فروم_واحد_مسار` | `auto_typing_final.main.find_source_files_from_one_path` | دالة |
| `اوتو_تيبينج_فينال_مين_جد_كل_ساورك_فيليس` | `auto_typing_final.main.find_all_source_files` | دالة |
| `اوتو_تيبينج_فينال_مين_خذ_بيثون_ساورك_فيليس` | `auto_typing_final.main.take_python_source_files` | دالة |
| `اوتو_تيبينج_فينال_مين_مين` | `auto_typing_final.main.main` | دالة |
| `اوتو_تيبينج_فينال_فيندير_يجنور_كومينت_TEXT` | `auto_typing_final.finder.IGNORE_COMMENT_TEXT` | ثابت |
