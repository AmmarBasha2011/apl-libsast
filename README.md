# مكتبة libsast للغة APL

مكتبة libsast للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `libsast`.

## التثبيت

```
عمار مكتبة تحميل libsast
```

أو من داخل مشروعك:

```apl
استورد libsast
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `libsast`، فلازم تكون متسطبة:

```
pip install libsast
```

## الكلمات اللي بتضيفها

**84 عنصراً عربياً** (الدوال: 84، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليبساست_ستانداردس_اقرأ_ستانداردس` | `libsast.standards.read_standards` | دالة |
| `ليبساست_ستانداردس_جلب_مابينج` | `libsast.standards.get_mapping` | دالة |
| `ليبساست_سكانير_سكانير` | `libsast.scanner.Scanner` | دالة |
| `ليبساست_سكانير_سكانير_جلب_سكان_فيليس` | `libsast.scanner.Scanner.get_scan_files` | دالة |
| `ليبساست_سكانير_سكانير_سكان` | `libsast.scanner.Scanner.scan` | دالة |
| `ليبساست_سكانير_سكانير_فاليدات_ملف` | `libsast.scanner.Scanner.validate_file` | دالة |
| `ليبساست_كور_تريسيتير_تس_ماتشير_تري_سيتير_ماتشير` | `libsast.core_treesitter.ts_matcher.TreeSitterMatcher` | دالة |
| `ليبساست_كور_تريسيتير_تس_ماتشير_تري_سيتير_ماتشير_أضف_فيندينج` | `libsast.core_treesitter.ts_matcher.TreeSitterMatcher.add_finding` | دالة |
| `ليبساست_كور_تريسيتير_تس_ماتشير_تري_سيتير_ماتشير_است_سكان` | `libsast.core_treesitter.ts_matcher.TreeSitterMatcher.ast_scan` | دالة |
| `ليبساست_كور_تريسيتير_تس_ماتشير_تري_سيتير_ماتشير_اقرأ_ملف_كونتينتس` | `libsast.core_treesitter.ts_matcher.TreeSitterMatcher.read_file_contents` | دالة |
| `ليبساست_كور_تريسيتير_تس_ماتشير_تري_سيتير_ماتشير_تس_ماتشير` | `libsast.core_treesitter.ts_matcher.TreeSitterMatcher.ts_matcher` | دالة |
| `ليبساست_كور_تريسيتير_تس_ماتشير_تري_سيتير_ماتشير_سكان` | `libsast.core_treesitter.ts_matcher.TreeSitterMatcher.scan` | دالة |
| `ليبساست_كور_تريسيتير_تس_ماتشير_تري_سيتير_ماتشير_فاليدات_روليس` | `libsast.core_treesitter.ts_matcher.TreeSitterMatcher.validate_rules` | دالة |
| `ليبساست_كور_تريسيتير_تس_ماتشير_طابق_تس_روليس_عند_ملف` | `libsast.core_treesitter.ts_matcher.match_ts_rules_on_file` | دالة |
| `ليبساست_كور_تريسيتير_لانجواجيس_ريسولف_ملف_لانجواج` | `libsast.core_treesitter.languages.resolve_file_language` | دالة |
| `ليبساست_كور_تريسيتير_لانجواجيس_يكستراكت_سكريبت_بايتات` | `libsast.core_treesitter.languages.extract_script_bytes` | دالة |
| `ليبساست_كور_تريسيتير_ماتشيرس_TS_طابق_ستراتيجي` | `libsast.core_treesitter.matchers.TSMatchStrategy` | دالة |
| `ليبساست_كور_تريسيتير_ماتشيرس_بارس_تري` | `libsast.core_treesitter.matchers.parse_tree` | دالة |
| `ليبساست_كور_تريسيتير_ماتشيرس_تري_سيتير` | `libsast.core_treesitter.matchers.TreeSitter` | دالة |
| `ليبساست_كور_تريسيتير_ماتشيرس_تري_سيتير_اند` | `libsast.core_treesitter.matchers.TreeSitterAnd` | دالة |
| `ليبساست_كور_تريسيتير_ماتشيرس_تري_سيتير_اند_نوت` | `libsast.core_treesitter.matchers.TreeSitterAndNot` | دالة |
| `ليبساست_كور_تريسيتير_ماتشيرس_تري_سيتير_اند_ور` | `libsast.core_treesitter.matchers.TreeSitterAndOr` | دالة |
| `ليبساست_كور_تريسيتير_ماتشيرس_تري_سيتير_ور` | `libsast.core_treesitter.matchers.TreeSitterOr` | دالة |
| `ليبساست_كور_تريسيتير_ماتشيرس_جد_كويري_مطابقات` | `libsast.core_treesitter.matchers.find_query_matches` | دالة |
| `ليبساست_كور_تريسيتير_ماتشيرس_رول_سوبورتس_لانجواج` | `libsast.core_treesitter.matchers.rule_supports_language` | دالة |
| `ليبساست_كور_تريسيتير_ماتشيرس_يكستراكت_سكوبيد_كونستانتس` | `libsast.core_treesitter.matchers.extract_scoped_constants` | دالة |
| `ليبساست_كور_تريسيتير_ماتشيرس_ينلين_تري_كونستانتس` | `libsast.core_treesitter.matchers.inline_tree_constants` | دالة |
| `ليبساست_كور_سجريب_سيمانتيك_سجريب_سيمانتيك_جريب` | `libsast.core_sgrep.semantic_sgrep.SemanticGrep` | دالة |
| `ليبساست_كور_سجريب_سيمانتيك_سجريب_سيمانتيك_جريب_سكان` | `libsast.core_sgrep.semantic_sgrep.SemanticGrep.scan` | دالة |
| `ليبساست_كور_سجريب_سيمانتيك_سجريب_سيمانتيك_جريب_فورمات_اوتبوت` | `libsast.core_sgrep.semantic_sgrep.SemanticGrep.format_output` | دالة |
| `ليبساست_كور_سجريب_سيمانتيك_سجريب_سيمانتيك_جريب_يكسباند_مابينجس` | `libsast.core_sgrep.semantic_sgrep.SemanticGrep.expand_mappings` | دالة |
| `ليبساست_كور_سجريب_هيلبيرس_باتش_باثس` | `libsast.core_sgrep.helpers.batch_paths` | دالة |
| `ليبساست_كور_سجريب_هيلبيرس_جلب_طابق_نص` | `libsast.core_sgrep.helpers.get_match_string` | دالة |
| `ليبساست_كور_سجريب_هيلبيرس_ميرج_سيمجريب_ريبورتس` | `libsast.core_sgrep.helpers.merge_semgrep_reports` | دالة |
| `ليبساست_كور_سجريب_هيلبيرس_ينفوك_سيمجريب` | `libsast.core_sgrep.helpers.invoke_semgrep` | دالة |
| `ليبساست_كور_ماتشير_باتيرن_ماتشير_باتيرن_ماتشير` | `libsast.core_matcher.pattern_matcher.PatternMatcher` | دالة |
| `ليبساست_كور_ماتشير_باتيرن_ماتشير_باتيرن_ماتشير_أضف_فيندينج` | `libsast.core_matcher.pattern_matcher.PatternMatcher.add_finding` | دالة |
| `ليبساست_كور_ماتشير_باتيرن_ماتشير_باتيرن_ماتشير_اقرأ_ملف_كونتينتس` | `libsast.core_matcher.pattern_matcher.PatternMatcher.read_file_contents` | دالة |
| `ليبساست_كور_ماتشير_باتيرن_ماتشير_باتيرن_ماتشير_باتيرن_ماتشير` | `libsast.core_matcher.pattern_matcher.PatternMatcher.pattern_matcher` | دالة |
| `ليبساست_كور_ماتشير_باتيرن_ماتشير_باتيرن_ماتشير_ريجيكس_سكان` | `libsast.core_matcher.pattern_matcher.PatternMatcher.regex_scan` | دالة |
| `ليبساست_كور_ماتشير_باتيرن_ماتشير_باتيرن_ماتشير_سكان` | `libsast.core_matcher.pattern_matcher.PatternMatcher.scan` | دالة |
| `ليبساست_كور_ماتشير_باتيرن_ماتشير_باتيرن_ماتشير_فاليدات_روليس` | `libsast.core_matcher.pattern_matcher.PatternMatcher.validate_rules` | دالة |
| `ليبساست_كور_ماتشير_تشويك_ماتشير_تشويك_ماتشير` | `libsast.core_matcher.choice_matcher.ChoiceMatcher` | دالة |
| `ليبساست_كور_ماتشير_تشويك_ماتشير_تشويك_ماتشير_أضف_فيندينج` | `libsast.core_matcher.choice_matcher.ChoiceMatcher.add_finding` | دالة |
| `ليبساست_كور_ماتشير_تشويك_ماتشير_تشويك_ماتشير_اقرأ_ملف_كونتينتس` | `libsast.core_matcher.choice_matcher.ChoiceMatcher.read_file_contents` | دالة |
| `ليبساست_كور_ماتشير_تشويك_ماتشير_تشويك_ماتشير_تشويك_ماتشير` | `libsast.core_matcher.choice_matcher.ChoiceMatcher.choice_matcher` | دالة |
| `ليبساست_كور_ماتشير_تشويك_ماتشير_تشويك_ماتشير_جد_تشويسيس` | `libsast.core_matcher.choice_matcher.ChoiceMatcher.find_choices` | دالة |
| `ليبساست_كور_ماتشير_تشويك_ماتشير_تشويك_ماتشير_ريجيكس_سكان` | `libsast.core_matcher.choice_matcher.ChoiceMatcher.regex_scan` | دالة |
| `ليبساست_كور_ماتشير_تشويك_ماتشير_تشويك_ماتشير_سكان` | `libsast.core_matcher.choice_matcher.ChoiceMatcher.scan` | دالة |
| `ليبساست_كور_ماتشير_تشويك_ماتشير_تشويك_ماتشير_فاليدات_روليس` | `libsast.core_matcher.choice_matcher.ChoiceMatcher.validate_rules` | دالة |
| `ليبساست_كور_ماتشير_ماتشيرس_جلب_بوس` | `libsast.core_matcher.matchers.get_pos` | دالة |
| `ليبساست_كور_ماتشير_ماتشيرس_ريجيكس` | `libsast.core_matcher.matchers.Regex` | دالة |
| `ليبساست_كور_ماتشير_ماتشيرس_ريجيكس_اند` | `libsast.core_matcher.matchers.RegexAnd` | دالة |
| `ليبساست_كور_ماتشير_ماتشيرس_ريجيكس_اند_نوت` | `libsast.core_matcher.matchers.RegexAndNot` | دالة |
| `ليبساست_كور_ماتشير_ماتشيرس_ريجيكس_اند_ور` | `libsast.core_matcher.matchers.RegexAndOr` | دالة |
| `ليبساست_كور_ماتشير_ماتشيرس_ريجيكس_ور` | `libsast.core_matcher.matchers.RegexOr` | دالة |
| `ليبساست_كور_ماتشير_ماتشيرس_طابق_ستراتيجي` | `libsast.core_matcher.matchers.MatchStrategy` | دالة |
| `ليبساست_كور_ماتشير_ماتشيرس_طابق_كوماند` | `libsast.core_matcher.matchers.MatchCommand` | دالة |
| `ليبساست_كور_ماتشير_هيلبيرس_جلب_روليس` | `libsast.core_matcher.helpers.get_rules` | دالة |
| `ليبساست_كور_ماتشير_هيلبيرس_جلب_طابق_أسطر` | `libsast.core_matcher.helpers.get_match_lines` | دالة |
| `ليبساست_كور_ماتشير_هيلبيرس_دونلود_رول` | `libsast.core_matcher.helpers.download_rule` | دالة |
| `ليبساست_كور_ماتشير_هيلبيرس_ستريب_كومينتس` | `libsast.core_matcher.helpers.strip_comments` | دالة |
| `ليبساست_كور_ماتشير_هيلبيرس_ستريب_كومينتس_1` | `libsast.core_matcher.helpers.strip_comments1` | دالة |
| `ليبساست_كور_ماتشير_هيلبيرس_ستريب_كومينتس_2` | `libsast.core_matcher.helpers.strip_comments2` | دالة |
| `ليبساست_كور_ماتشير_هيلبيرس_كومينت_ريبلاسير` | `libsast.core_matcher.helpers.comment_replacer` | دالة |
| `ليبساست_كور_ماتشير_هيلبيرس_هل_ملف_فاليد` | `libsast.core_matcher.helpers.is_file_valid` | دالة |
| `ليبساست_كومون_اقرأ_يامل` | `libsast.common.read_yaml` | دالة |
| `ليبساست_كومون_بروجريس_بار` | `libsast.common.ProgressBar` | دالة |
| `ليبساست_كومون_بروجريس_بار_بروجريس_برينت` | `libsast.common.ProgressBar.progress_print` | دالة |
| `ليبساست_كومون_بروجريس_بار_بروجريس_فونكتيون` | `libsast.common.ProgressBar.progress_function` | دالة |
| `ليبساست_كومون_بروجريس_بار_بروجريس_لوب` | `libsast.common.ProgressBar.progress_loop` | دالة |
| `ليبساست_كومون_جلب_وركير_عدد` | `libsast.common.get_worker_count` | دالة |
| `ليبساست_يكسيبتيونس_باتيرن_مفتاح_ميسينج_خطأ` | `libsast.exceptions.PatternKeyMissingError` | دالة |
| `ليبساست_يكسيبتيونس_رول_بروسيسينج_خطأ` | `libsast.exceptions.RuleProcessingError` | دالة |
| `ليبساست_يكسيبتيونس_رول_دونلود_خطأ` | `libsast.exceptions.RuleDownloadError` | دالة |
| `ليبساست_يكسيبتيونس_ليبساست_خطأ` | `libsast.exceptions.LibsastError` | دالة |
| `ليبساست_يكسيبتيونس_ماتشير_نوت_فاوند_خطأ` | `libsast.exceptions.MatcherNotFoundError` | دالة |
| `ليبساست_يكسيبتيونس_ميسينج_رول_خطأ` | `libsast.exceptions.MissingRuleError` | دالة |
| `ليبساست_يكسيبتيونس_نوع_مفتاح_ميسينج_خطأ` | `libsast.exceptions.TypeKeyMissingError` | دالة |
| `ليبساست_يكسيبتيونس_يامل_رول_بارس_خطأ` | `libsast.exceptions.YamlRuleParseError` | دالة |
| `ليبساست_يكسيبتيونس_يامل_رول_حمّل_خطأ` | `libsast.exceptions.YamlRuleLoadError` | دالة |
| `ليبساست_يكسيبتيونس_ينفاليد_رول_خطأ` | `libsast.exceptions.InvalidRuleError` | دالة |
| `ليبساست_يكسيبتيونس_ينفاليد_رول_فورمات_خطأ` | `libsast.exceptions.InvalidRuleFormatError` | دالة |
| `ليبساست_يكسيبتيونس_ينفاليد_مسار_خطأ` | `libsast.exceptions.InvalidPathError` | دالة |
