# مكتبة oslo_policy للغة APL

مكتبة oslo_policy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oslo_policy`.

## التثبيت

```
عمار مكتبة تحميل oslo_policy
```

أو من داخل مشروعك:

```apl
استورد oslo_policy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `oslo_policy`، فلازم تكون متسطبة:

```
pip install oslo.policy
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 42، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وسلو_بوليسي_بوليسي_بارس_ملف_كونتينتس` | `oslo_policy.policy.parse_file_contents` | دالة |
| `وسلو_بوليسي_بوليسي_بوليسي_نوت_اوثوريزيد` | `oslo_policy.policy.PolicyNotAuthorized` | دالة |
| `وسلو_بوليسي_بوليسي_بوليسي_نوت_ريجيستيريد` | `oslo_policy.policy.PolicyNotRegistered` | دالة |
| `وسلو_بوليسي_بوليسي_دوبليكات_بوليسي_خطأ` | `oslo_policy.policy.DuplicatePolicyError` | دالة |
| `وسلو_بوليسي_بوليسي_دوكومينتيد_رول_افتراضي` | `oslo_policy.policy.DocumentedRuleDefault` | دالة |
| `وسلو_بوليسي_بوليسي_ديبريكاتيد_رول` | `oslo_policy.policy.DeprecatedRule` | دالة |
| `وسلو_بوليسي_بوليسي_رول_افتراضي` | `oslo_policy.policy.RuleDefault` | دالة |
| `وسلو_بوليسي_بوليسي_روليس` | `oslo_policy.policy.Rules` | دالة |
| `وسلو_بوليسي_بوليسي_روليس_حمّل` | `oslo_policy.policy.Rules.load` | دالة |
| `وسلو_بوليسي_بوليسي_روليس_فروم_قاموس` | `oslo_policy.policy.Rules.from_dict` | دالة |
| `وسلو_بوليسي_بوليسي_وبيراتيون` | `oslo_policy.policy.Operation` | دالة |
| `وسلو_بوليسي_بوليسي_ينفاليد_ديفينيتيون_خطأ` | `oslo_policy.policy.InvalidDefinitionError` | دالة |
| `وسلو_بوليسي_بوليسي_ينفاليد_رول_افتراضي` | `oslo_policy.policy.InvalidRuleDefault` | دالة |
| `وسلو_بوليسي_بوليسي_ينفاليد_سكوب` | `oslo_policy.policy.InvalidScope` | دالة |
| `وسلو_بوليسي_بوليسي_ينفاليد_كونتيكست_وبجيكت` | `oslo_policy.policy.InvalidContextObject` | دالة |
| `وسلو_بوليسي_بوليسي_ينفورسير` | `oslo_policy.policy.Enforcer` | دالة |
| `وسلو_بوليسي_بوليسي_ينفورسير_امسح` | `oslo_policy.policy.Enforcer.clear` | دالة |
| `وسلو_بوليسي_بوليسي_ينفورسير_اوثوريز` | `oslo_policy.policy.Enforcer.authorize` | دالة |
| `وسلو_بوليسي_بوليسي_ينفورسير_تشيك_روليس` | `oslo_policy.policy.Enforcer.check_rules` | دالة |
| `وسلو_بوليسي_بوليسي_ينفورسير_حمّل_روليس` | `oslo_policy.policy.Enforcer.load_rules` | دالة |
| `وسلو_بوليسي_بوليسي_ينفورسير_ريجيستير_افتراضي` | `oslo_policy.policy.Enforcer.register_default` | دالة |
| `وسلو_بوليسي_بوليسي_ينفورسير_ريجيستير_ديفاولتس` | `oslo_policy.policy.Enforcer.register_defaults` | دالة |
| `وسلو_بوليسي_بوليسي_ينفورسير_ضبط_روليس` | `oslo_policy.policy.Enforcer.set_rules` | دالة |
| `وسلو_بوليسي_بوليسي_ينفورسير_ينفورك` | `oslo_policy.policy.Enforcer.enforce` | دالة |
| `وسلو_بوليسي_جينيراتور_جلب_بوليسيس_قاموس` | `oslo_policy.generator.get_policies_dict` | دالة |
| `وسلو_بوليسي_جينيراتور_جينيرات_بوليسي` | `oslo_policy.generator.generate_policy` | دالة |
| `وسلو_بوليسي_جينيراتور_جينيرات_عينة` | `oslo_policy.generator.generate_sample` | دالة |
| `وسلو_بوليسي_جينيراتور_عند_حمّل_فيلور_رد_نداء` | `oslo_policy.generator.on_load_failure_callback` | دالة |
| `وسلو_بوليسي_جينيراتور_فاليدات_بوليسي` | `oslo_policy.generator.validate_policy` | دالة |
| `وسلو_بوليسي_جينيراتور_قائمة_ريدوندانت` | `oslo_policy.generator.list_redundant` | دالة |
| `وسلو_بوليسي_جينيراتور_كونفيرت_بوليسي_جسون_إلى_يامل` | `oslo_policy.generator.convert_policy_json_to_yaml` | دالة |
| `وسلو_بوليسي_جينيراتور_وبجراد_بوليسي` | `oslo_policy.generator.upgrade_policy` | دالة |
| `وسلو_بوليسي_شيل_تول` | `oslo_policy.shell.tool` | دالة |
| `وسلو_بوليسي_شيل_سطّح` | `oslo_policy.shell.flatten` | دالة |
| `وسلو_بوليسي_شيل_فاك_ينفورسير` | `oslo_policy.shell.FakeEnforcer` | دالة |
| `وسلو_بوليسي_شيل_مين` | `oslo_policy.shell.main` | دالة |
| `وسلو_بوليسي_فيكستور_هتب_تشيك_فيكستور` | `oslo_policy.fixture.HttpCheckFixture` | دالة |
| `وسلو_بوليسي_فيكستور_هتب_تشيك_فيكستور_ضبط_وب` | `oslo_policy.fixture.HttpCheckFixture.setUp` | دالة |
| `وسلو_بوليسي_فيكستور_هتبس_تشيك_فيكستور` | `oslo_policy.fixture.HttpsCheckFixture` | دالة |
| `وسلو_بوليسي_فيكستور_هتبس_تشيك_فيكستور_ضبط_وب` | `oslo_policy.fixture.HttpsCheckFixture.setUp` | دالة |
| `وسلو_بوليسي_وبتس_ضبط_ديفاولتس` | `oslo_policy.opts.set_defaults` | دالة |
| `وسلو_بوليسي_وبتس_قائمة_وبتس` | `oslo_policy.opts.list_opts` | دالة |
