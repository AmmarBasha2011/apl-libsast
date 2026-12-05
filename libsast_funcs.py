"""مولّد تلقائياً — مكتبة libsast لـ APL.

مكتبة libsast للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية libsast، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIBSAST_FUNCS = {
    "ليبساست_ستانداردس_اقرأ_ستانداردس": "libsast.standards.read_standards",
    "ليبساست_ستانداردس_جلب_مابينج": "libsast.standards.get_mapping",
    "ليبساست_سكانير_سكانير": "libsast.scanner.Scanner",
    "ليبساست_سكانير_سكانير_جلب_سكان_فيليس": "libsast.scanner.Scanner.get_scan_files",
    "ليبساست_سكانير_سكانير_سكان": "libsast.scanner.Scanner.scan",
    "ليبساست_سكانير_سكانير_فاليدات_ملف": "libsast.scanner.Scanner.validate_file",
    "ليبساست_كور_تريسيتير_تس_ماتشير_تري_سيتير_ماتشير": "libsast.core_treesitter.ts_matcher.TreeSitterMatcher",
    "ليبساست_كور_تريسيتير_تس_ماتشير_تري_سيتير_ماتشير_أضف_فيندينج": "libsast.core_treesitter.ts_matcher.TreeSitterMatcher.add_finding",
    "ليبساست_كور_تريسيتير_تس_ماتشير_تري_سيتير_ماتشير_است_سكان": "libsast.core_treesitter.ts_matcher.TreeSitterMatcher.ast_scan",
    "ليبساست_كور_تريسيتير_تس_ماتشير_تري_سيتير_ماتشير_اقرأ_ملف_كونتينتس": "libsast.core_treesitter.ts_matcher.TreeSitterMatcher.read_file_contents",
    "ليبساست_كور_تريسيتير_تس_ماتشير_تري_سيتير_ماتشير_تس_ماتشير": "libsast.core_treesitter.ts_matcher.TreeSitterMatcher.ts_matcher",
    "ليبساست_كور_تريسيتير_تس_ماتشير_تري_سيتير_ماتشير_سكان": "libsast.core_treesitter.ts_matcher.TreeSitterMatcher.scan",
    "ليبساست_كور_تريسيتير_تس_ماتشير_تري_سيتير_ماتشير_فاليدات_روليس": "libsast.core_treesitter.ts_matcher.TreeSitterMatcher.validate_rules",
    "ليبساست_كور_تريسيتير_تس_ماتشير_طابق_تس_روليس_عند_ملف": "libsast.core_treesitter.ts_matcher.match_ts_rules_on_file",
    "ليبساست_كور_تريسيتير_لانجواجيس_ريسولف_ملف_لانجواج": "libsast.core_treesitter.languages.resolve_file_language",
    "ليبساست_كور_تريسيتير_لانجواجيس_يكستراكت_سكريبت_بايتات": "libsast.core_treesitter.languages.extract_script_bytes",
    "ليبساست_كور_تريسيتير_ماتشيرس_TS_طابق_ستراتيجي": "libsast.core_treesitter.matchers.TSMatchStrategy",
    "ليبساست_كور_تريسيتير_ماتشيرس_بارس_تري": "libsast.core_treesitter.matchers.parse_tree",
    "ليبساست_كور_تريسيتير_ماتشيرس_تري_سيتير": "libsast.core_treesitter.matchers.TreeSitter",
    "ليبساست_كور_تريسيتير_ماتشيرس_تري_سيتير_اند": "libsast.core_treesitter.matchers.TreeSitterAnd",
    "ليبساست_كور_تريسيتير_ماتشيرس_تري_سيتير_اند_نوت": "libsast.core_treesitter.matchers.TreeSitterAndNot",
    "ليبساست_كور_تريسيتير_ماتشيرس_تري_سيتير_اند_ور": "libsast.core_treesitter.matchers.TreeSitterAndOr",
    "ليبساست_كور_تريسيتير_ماتشيرس_تري_سيتير_ور": "libsast.core_treesitter.matchers.TreeSitterOr",
    "ليبساست_كور_تريسيتير_ماتشيرس_جد_كويري_مطابقات": "libsast.core_treesitter.matchers.find_query_matches",
    "ليبساست_كور_تريسيتير_ماتشيرس_رول_سوبورتس_لانجواج": "libsast.core_treesitter.matchers.rule_supports_language",
    "ليبساست_كور_تريسيتير_ماتشيرس_يكستراكت_سكوبيد_كونستانتس": "libsast.core_treesitter.matchers.extract_scoped_constants",
    "ليبساست_كور_تريسيتير_ماتشيرس_ينلين_تري_كونستانتس": "libsast.core_treesitter.matchers.inline_tree_constants",
    "ليبساست_كور_سجريب_سيمانتيك_سجريب_سيمانتيك_جريب": "libsast.core_sgrep.semantic_sgrep.SemanticGrep",
    "ليبساست_كور_سجريب_سيمانتيك_سجريب_سيمانتيك_جريب_سكان": "libsast.core_sgrep.semantic_sgrep.SemanticGrep.scan",
    "ليبساست_كور_سجريب_سيمانتيك_سجريب_سيمانتيك_جريب_فورمات_اوتبوت": "libsast.core_sgrep.semantic_sgrep.SemanticGrep.format_output",
    "ليبساست_كور_سجريب_سيمانتيك_سجريب_سيمانتيك_جريب_يكسباند_مابينجس": "libsast.core_sgrep.semantic_sgrep.SemanticGrep.expand_mappings",
    "ليبساست_كور_سجريب_هيلبيرس_باتش_باثس": "libsast.core_sgrep.helpers.batch_paths",
    "ليبساست_كور_سجريب_هيلبيرس_جلب_طابق_نص": "libsast.core_sgrep.helpers.get_match_string",
    "ليبساست_كور_سجريب_هيلبيرس_ميرج_سيمجريب_ريبورتس": "libsast.core_sgrep.helpers.merge_semgrep_reports",
    "ليبساست_كور_سجريب_هيلبيرس_ينفوك_سيمجريب": "libsast.core_sgrep.helpers.invoke_semgrep",
    "ليبساست_كور_ماتشير_باتيرن_ماتشير_باتيرن_ماتشير": "libsast.core_matcher.pattern_matcher.PatternMatcher",
    "ليبساست_كور_ماتشير_باتيرن_ماتشير_باتيرن_ماتشير_أضف_فيندينج": "libsast.core_matcher.pattern_matcher.PatternMatcher.add_finding",
    "ليبساست_كور_ماتشير_باتيرن_ماتشير_باتيرن_ماتشير_اقرأ_ملف_كونتينتس": "libsast.core_matcher.pattern_matcher.PatternMatcher.read_file_contents",
    "ليبساست_كور_ماتشير_باتيرن_ماتشير_باتيرن_ماتشير_باتيرن_ماتشير": "libsast.core_matcher.pattern_matcher.PatternMatcher.pattern_matcher",
    "ليبساست_كور_ماتشير_باتيرن_ماتشير_باتيرن_ماتشير_ريجيكس_سكان": "libsast.core_matcher.pattern_matcher.PatternMatcher.regex_scan",
    "ليبساست_كور_ماتشير_باتيرن_ماتشير_باتيرن_ماتشير_سكان": "libsast.core_matcher.pattern_matcher.PatternMatcher.scan",
    "ليبساست_كور_ماتشير_باتيرن_ماتشير_باتيرن_ماتشير_فاليدات_روليس": "libsast.core_matcher.pattern_matcher.PatternMatcher.validate_rules",
    "ليبساست_كور_ماتشير_تشويك_ماتشير_تشويك_ماتشير": "libsast.core_matcher.choice_matcher.ChoiceMatcher",
    "ليبساست_كور_ماتشير_تشويك_ماتشير_تشويك_ماتشير_أضف_فيندينج": "libsast.core_matcher.choice_matcher.ChoiceMatcher.add_finding",
    "ليبساست_كور_ماتشير_تشويك_ماتشير_تشويك_ماتشير_اقرأ_ملف_كونتينتس": "libsast.core_matcher.choice_matcher.ChoiceMatcher.read_file_contents",
    "ليبساست_كور_ماتشير_تشويك_ماتشير_تشويك_ماتشير_تشويك_ماتشير": "libsast.core_matcher.choice_matcher.ChoiceMatcher.choice_matcher",
    "ليبساست_كور_ماتشير_تشويك_ماتشير_تشويك_ماتشير_جد_تشويسيس": "libsast.core_matcher.choice_matcher.ChoiceMatcher.find_choices",
    "ليبساست_كور_ماتشير_تشويك_ماتشير_تشويك_ماتشير_ريجيكس_سكان": "libsast.core_matcher.choice_matcher.ChoiceMatcher.regex_scan",
    "ليبساست_كور_ماتشير_تشويك_ماتشير_تشويك_ماتشير_سكان": "libsast.core_matcher.choice_matcher.ChoiceMatcher.scan",
    "ليبساست_كور_ماتشير_تشويك_ماتشير_تشويك_ماتشير_فاليدات_روليس": "libsast.core_matcher.choice_matcher.ChoiceMatcher.validate_rules",
    "ليبساست_كور_ماتشير_ماتشيرس_جلب_بوس": "libsast.core_matcher.matchers.get_pos",
    "ليبساست_كور_ماتشير_ماتشيرس_ريجيكس": "libsast.core_matcher.matchers.Regex",
    "ليبساست_كور_ماتشير_ماتشيرس_ريجيكس_اند": "libsast.core_matcher.matchers.RegexAnd",
    "ليبساست_كور_ماتشير_ماتشيرس_ريجيكس_اند_نوت": "libsast.core_matcher.matchers.RegexAndNot",
    "ليبساست_كور_ماتشير_ماتشيرس_ريجيكس_اند_ور": "libsast.core_matcher.matchers.RegexAndOr",
    "ليبساست_كور_ماتشير_ماتشيرس_ريجيكس_ور": "libsast.core_matcher.matchers.RegexOr",
    "ليبساست_كور_ماتشير_ماتشيرس_طابق_ستراتيجي": "libsast.core_matcher.matchers.MatchStrategy",
    "ليبساست_كور_ماتشير_ماتشيرس_طابق_كوماند": "libsast.core_matcher.matchers.MatchCommand",
    "ليبساست_كور_ماتشير_هيلبيرس_جلب_روليس": "libsast.core_matcher.helpers.get_rules",
    "ليبساست_كور_ماتشير_هيلبيرس_جلب_طابق_أسطر": "libsast.core_matcher.helpers.get_match_lines",
    "ليبساست_كور_ماتشير_هيلبيرس_دونلود_رول": "libsast.core_matcher.helpers.download_rule",
    "ليبساست_كور_ماتشير_هيلبيرس_ستريب_كومينتس": "libsast.core_matcher.helpers.strip_comments",
    "ليبساست_كور_ماتشير_هيلبيرس_ستريب_كومينتس_1": "libsast.core_matcher.helpers.strip_comments1",
    "ليبساست_كور_ماتشير_هيلبيرس_ستريب_كومينتس_2": "libsast.core_matcher.helpers.strip_comments2",
    "ليبساست_كور_ماتشير_هيلبيرس_كومينت_ريبلاسير": "libsast.core_matcher.helpers.comment_replacer",
    "ليبساست_كور_ماتشير_هيلبيرس_هل_ملف_فاليد": "libsast.core_matcher.helpers.is_file_valid",
    "ليبساست_كومون_اقرأ_يامل": "libsast.common.read_yaml",
    "ليبساست_كومون_بروجريس_بار": "libsast.common.ProgressBar",
    "ليبساست_كومون_بروجريس_بار_بروجريس_برينت": "libsast.common.ProgressBar.progress_print",
    "ليبساست_كومون_بروجريس_بار_بروجريس_فونكتيون": "libsast.common.ProgressBar.progress_function",
    "ليبساست_كومون_بروجريس_بار_بروجريس_لوب": "libsast.common.ProgressBar.progress_loop",
    "ليبساست_كومون_جلب_وركير_عدد": "libsast.common.get_worker_count",
    "ليبساست_يكسيبتيونس_باتيرن_مفتاح_ميسينج_خطأ": "libsast.exceptions.PatternKeyMissingError",
    "ليبساست_يكسيبتيونس_رول_بروسيسينج_خطأ": "libsast.exceptions.RuleProcessingError",
    "ليبساست_يكسيبتيونس_رول_دونلود_خطأ": "libsast.exceptions.RuleDownloadError",
    "ليبساست_يكسيبتيونس_ليبساست_خطأ": "libsast.exceptions.LibsastError",
    "ليبساست_يكسيبتيونس_ماتشير_نوت_فاوند_خطأ": "libsast.exceptions.MatcherNotFoundError",
    "ليبساست_يكسيبتيونس_ميسينج_رول_خطأ": "libsast.exceptions.MissingRuleError",
    "ليبساست_يكسيبتيونس_نوع_مفتاح_ميسينج_خطأ": "libsast.exceptions.TypeKeyMissingError",
    "ليبساست_يكسيبتيونس_يامل_رول_بارس_خطأ": "libsast.exceptions.YamlRuleParseError",
    "ليبساست_يكسيبتيونس_يامل_رول_حمّل_خطأ": "libsast.exceptions.YamlRuleLoadError",
    "ليبساست_يكسيبتيونس_ينفاليد_رول_خطأ": "libsast.exceptions.InvalidRuleError",
    "ليبساست_يكسيبتيونس_ينفاليد_رول_فورمات_خطأ": "libsast.exceptions.InvalidRuleFormatError",
    "ليبساست_يكسيبتيونس_ينفاليد_مسار_خطأ": "libsast.exceptions.InvalidPathError",
}

LIBSAST_CONSTS = {
}

IMPORT_MODULES = ['libsast', 'libsast.common', 'libsast.core_matcher.choice_matcher', 'libsast.core_matcher.helpers', 'libsast.core_matcher.matchers', 'libsast.core_matcher.pattern_matcher', 'libsast.core_sgrep.helpers', 'libsast.core_sgrep.semantic_sgrep', 'libsast.core_treesitter.languages', 'libsast.core_treesitter.matchers', 'libsast.core_treesitter.ts_matcher', 'libsast.exceptions', 'libsast.scanner', 'libsast.standards']
IMPORT_CHECK = r"(?<![\w.])(?:libsast)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIBSAST_HELP = [
    "# libsast - مكتبة libsast للغة APL",
]

_LIBSAST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _libsast_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIBSAST_CONSTS:
        return LIBSAST_CONSTS[word]
    if word in LIBSAST_FUNCS:
        return LIBSAST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIBSAST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIBSAST_TOKEN.sub(_libsast_replace, text)
