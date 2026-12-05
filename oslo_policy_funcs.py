"""مولّد تلقائياً — مكتبة oslo_policy لـ APL.

مكتبة oslo_policy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oslo_policy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSLO_POLICY_FUNCS = {
    "وسلو_بوليسي_بوليسي_بارس_ملف_كونتينتس": "oslo_policy.policy.parse_file_contents",
    "وسلو_بوليسي_بوليسي_بوليسي_نوت_اوثوريزيد": "oslo_policy.policy.PolicyNotAuthorized",
    "وسلو_بوليسي_بوليسي_بوليسي_نوت_ريجيستيريد": "oslo_policy.policy.PolicyNotRegistered",
    "وسلو_بوليسي_بوليسي_دوبليكات_بوليسي_خطأ": "oslo_policy.policy.DuplicatePolicyError",
    "وسلو_بوليسي_بوليسي_دوكومينتيد_رول_افتراضي": "oslo_policy.policy.DocumentedRuleDefault",
    "وسلو_بوليسي_بوليسي_ديبريكاتيد_رول": "oslo_policy.policy.DeprecatedRule",
    "وسلو_بوليسي_بوليسي_رول_افتراضي": "oslo_policy.policy.RuleDefault",
    "وسلو_بوليسي_بوليسي_روليس": "oslo_policy.policy.Rules",
    "وسلو_بوليسي_بوليسي_روليس_حمّل": "oslo_policy.policy.Rules.load",
    "وسلو_بوليسي_بوليسي_روليس_فروم_قاموس": "oslo_policy.policy.Rules.from_dict",
    "وسلو_بوليسي_بوليسي_وبيراتيون": "oslo_policy.policy.Operation",
    "وسلو_بوليسي_بوليسي_ينفاليد_ديفينيتيون_خطأ": "oslo_policy.policy.InvalidDefinitionError",
    "وسلو_بوليسي_بوليسي_ينفاليد_رول_افتراضي": "oslo_policy.policy.InvalidRuleDefault",
    "وسلو_بوليسي_بوليسي_ينفاليد_سكوب": "oslo_policy.policy.InvalidScope",
    "وسلو_بوليسي_بوليسي_ينفاليد_كونتيكست_وبجيكت": "oslo_policy.policy.InvalidContextObject",
    "وسلو_بوليسي_بوليسي_ينفورسير": "oslo_policy.policy.Enforcer",
    "وسلو_بوليسي_بوليسي_ينفورسير_امسح": "oslo_policy.policy.Enforcer.clear",
    "وسلو_بوليسي_بوليسي_ينفورسير_اوثوريز": "oslo_policy.policy.Enforcer.authorize",
    "وسلو_بوليسي_بوليسي_ينفورسير_تشيك_روليس": "oslo_policy.policy.Enforcer.check_rules",
    "وسلو_بوليسي_بوليسي_ينفورسير_حمّل_روليس": "oslo_policy.policy.Enforcer.load_rules",
    "وسلو_بوليسي_بوليسي_ينفورسير_ريجيستير_افتراضي": "oslo_policy.policy.Enforcer.register_default",
    "وسلو_بوليسي_بوليسي_ينفورسير_ريجيستير_ديفاولتس": "oslo_policy.policy.Enforcer.register_defaults",
    "وسلو_بوليسي_بوليسي_ينفورسير_ضبط_روليس": "oslo_policy.policy.Enforcer.set_rules",
    "وسلو_بوليسي_بوليسي_ينفورسير_ينفورك": "oslo_policy.policy.Enforcer.enforce",
    "وسلو_بوليسي_جينيراتور_جلب_بوليسيس_قاموس": "oslo_policy.generator.get_policies_dict",
    "وسلو_بوليسي_جينيراتور_جينيرات_بوليسي": "oslo_policy.generator.generate_policy",
    "وسلو_بوليسي_جينيراتور_جينيرات_عينة": "oslo_policy.generator.generate_sample",
    "وسلو_بوليسي_جينيراتور_عند_حمّل_فيلور_رد_نداء": "oslo_policy.generator.on_load_failure_callback",
    "وسلو_بوليسي_جينيراتور_فاليدات_بوليسي": "oslo_policy.generator.validate_policy",
    "وسلو_بوليسي_جينيراتور_قائمة_ريدوندانت": "oslo_policy.generator.list_redundant",
    "وسلو_بوليسي_جينيراتور_كونفيرت_بوليسي_جسون_إلى_يامل": "oslo_policy.generator.convert_policy_json_to_yaml",
    "وسلو_بوليسي_جينيراتور_وبجراد_بوليسي": "oslo_policy.generator.upgrade_policy",
    "وسلو_بوليسي_شيل_تول": "oslo_policy.shell.tool",
    "وسلو_بوليسي_شيل_سطّح": "oslo_policy.shell.flatten",
    "وسلو_بوليسي_شيل_فاك_ينفورسير": "oslo_policy.shell.FakeEnforcer",
    "وسلو_بوليسي_شيل_مين": "oslo_policy.shell.main",
    "وسلو_بوليسي_فيكستور_هتب_تشيك_فيكستور": "oslo_policy.fixture.HttpCheckFixture",
    "وسلو_بوليسي_فيكستور_هتب_تشيك_فيكستور_ضبط_وب": "oslo_policy.fixture.HttpCheckFixture.setUp",
    "وسلو_بوليسي_فيكستور_هتبس_تشيك_فيكستور": "oslo_policy.fixture.HttpsCheckFixture",
    "وسلو_بوليسي_فيكستور_هتبس_تشيك_فيكستور_ضبط_وب": "oslo_policy.fixture.HttpsCheckFixture.setUp",
    "وسلو_بوليسي_وبتس_ضبط_ديفاولتس": "oslo_policy.opts.set_defaults",
    "وسلو_بوليسي_وبتس_قائمة_وبتس": "oslo_policy.opts.list_opts",
}

OSLO_POLICY_CONSTS = {
}

IMPORT_MODULES = ['oslo_policy', 'oslo_policy.fixture', 'oslo_policy.generator', 'oslo_policy.opts', 'oslo_policy.policy', 'oslo_policy.shell']
IMPORT_CHECK = r"(?<![\w.])(?:oslo_policy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSLO_POLICY_HELP = [
    "# oslo_policy - مكتبة oslo_policy للغة APL",
]

_OSLO_POLICY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oslo_policy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSLO_POLICY_CONSTS:
        return OSLO_POLICY_CONSTS[word]
    if word in OSLO_POLICY_FUNCS:
        return OSLO_POLICY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSLO_POLICY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSLO_POLICY_TOKEN.sub(_oslo_policy_replace, text)
