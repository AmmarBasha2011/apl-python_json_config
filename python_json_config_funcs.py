"""مولّد تلقائياً — مكتبة python_json_config لـ APL.

مكتبة python_json_config للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية python_json_config، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_JSON_CONFIG_FUNCS = {
    "بيثون_جسون_إعداد_إعداد_بويلدير_إعداد_بويلدير": "python_json_config.config_builder.ConfigBuilder",
    "بيثون_جسون_إعداد_إعداد_بويلدير_إعداد_بويلدير_أضف_ريكويريد_فيلد": "python_json_config.config_builder.ConfigBuilder.add_required_field",
    "بيثون_جسون_إعداد_إعداد_بويلدير_إعداد_بويلدير_أضف_ريكويريد_فيلدس": "python_json_config.config_builder.ConfigBuilder.add_required_fields",
    "بيثون_جسون_إعداد_إعداد_بويلدير_إعداد_بويلدير_أضف_وبتيونال_فيلد": "python_json_config.config_builder.ConfigBuilder.add_optional_field",
    "بيثون_جسون_إعداد_إعداد_بويلدير_إعداد_بويلدير_أضف_وبتيونال_فيلدس": "python_json_config.config_builder.ConfigBuilder.add_optional_fields",
    "بيثون_جسون_إعداد_إعداد_بويلدير_إعداد_بويلدير_بارس_إعداد": "python_json_config.config_builder.ConfigBuilder.parse_config",
    "بيثون_جسون_إعداد_إعداد_بويلدير_إعداد_بويلدير_ترانسفورم_فيلد_قيمة": "python_json_config.config_builder.ConfigBuilder.transform_field_value",
    "بيثون_جسون_إعداد_إعداد_بويلدير_إعداد_بويلدير_ضبط_فيلد_اكسيس_ريكويريد": "python_json_config.config_builder.ConfigBuilder.set_field_access_required",
    "بيثون_جسون_إعداد_إعداد_بويلدير_إعداد_بويلدير_ضبط_فيلد_اكسيس_وبتيونال": "python_json_config.config_builder.ConfigBuilder.set_field_access_optional",
    "بيثون_جسون_إعداد_إعداد_بويلدير_إعداد_بويلدير_فاليدات_فيلد_قيمة": "python_json_config.config_builder.ConfigBuilder.validate_field_value",
    "بيثون_جسون_إعداد_إعداد_بويلدير_إعداد_بويلدير_فاليدات_فيلد_نوع": "python_json_config.config_builder.ConfigBuilder.validate_field_type",
    "بيثون_جسون_إعداد_إعداد_بويلدير_إعداد_بويلدير_فاليدات_ويث_ستشيما": "python_json_config.config_builder.ConfigBuilder.validate_with_schema",
    "بيثون_جسون_إعداد_إعداد_بويلدير_إعداد_بويلدير_ميرج_ويث_ينف_فاريابليس": "python_json_config.config_builder.ConfigBuilder.merge_with_env_variables",
    "بيثون_جسون_إعداد_إعداد_نود_إعداد": "python_json_config.config_node.Config",
    "بيثون_جسون_إعداد_إعداد_نود_إعداد_نود": "python_json_config.config_node.ConfigNode",
    "بيثون_جسون_إعداد_إعداد_نود_إعداد_نود_أضف": "python_json_config.config_node.ConfigNode.add",
    "بيثون_جسون_إعداد_إعداد_نود_إعداد_نود_إلى_جسون": "python_json_config.config_node.ConfigNode.to_json",
    "بيثون_جسون_إعداد_إعداد_نود_إعداد_نود_إلى_قاموس": "python_json_config.config_node.ConfigNode.to_dict",
    "بيثون_جسون_إعداد_إعداد_نود_إعداد_نود_إلى_مسجباك": "python_json_config.config_node.ConfigNode.to_msgpack",
    "بيثون_جسون_إعداد_إعداد_نود_إعداد_نود_جلب": "python_json_config.config_node.ConfigNode.get",
    "بيثون_جسون_إعداد_إعداد_نود_إعداد_نود_حدّث": "python_json_config.config_node.ConfigNode.update",
    "بيثون_جسون_إعداد_إعداد_نود_إعداد_نود_عناصر": "python_json_config.config_node.ConfigNode.items",
    "بيثون_جسون_إعداد_إعداد_نود_إعداد_نود_فروم_مسجباك": "python_json_config.config_node.ConfigNode.from_msgpack",
    "بيثون_جسون_إعداد_إعداد_نود_إعداد_نود_قيم": "python_json_config.config_node.ConfigNode.values",
    "بيثون_جسون_إعداد_إعداد_نود_إعداد_نود_مفاتيح": "python_json_config.config_node.ConfigNode.keys",
    "بيثون_جسون_إعداد_إعداد_نود_إعداد_نود_ميرج_ويث_ينف_فاريابليس": "python_json_config.config_node.ConfigNode.merge_with_env_variables",
    "بيثون_جسون_إعداد_ترانسفورميرس_جينيريك_ترانسفورميرس_إلى_فرق_زمني": "python_json_config.transformers.generic_transformers.to_timedelta",
    "بيثون_جسون_إعداد_فاليداتورس_جينيريك_فاليداتورس_هل_فاليد_تشويك": "python_json_config.validators.generic_validators.is_valid_choice",
    "بيثون_جسون_إعداد_فاليداتورس_جينيريك_فاليداتورس_هل_فرق_زمني": "python_json_config.validators.generic_validators.is_timedelta",
    "بيثون_جسون_إعداد_فاليداتورس_نيتورك_فاليداتورس_هل_ونريسيرفيد_بورت": "python_json_config.validators.network_validators.is_unreserved_port",
    "بيثون_جسون_إعداد_فاليداتورس_نيتورك_فاليداتورس_هل_يبف_4_ادريس": "python_json_config.validators.network_validators.is_ipv4_address",
    "بيثون_جسون_إعداد_وتيلس_بارس_ينف_فاريابل_اسم": "python_json_config.utils.parse_env_variable_name",
    "بيثون_جسون_إعداد_وتيلس_نورماليز_مسار": "python_json_config.utils.normalize_path",
}

PYTHON_JSON_CONFIG_CONSTS = {
}

IMPORT_MODULES = ['python_json_config', 'python_json_config.config_builder', 'python_json_config.config_node', 'python_json_config.transformers.generic_transformers', 'python_json_config.utils', 'python_json_config.validators.generic_validators', 'python_json_config.validators.network_validators']
IMPORT_CHECK = r"(?<![\w.])(?:python_json_config)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_JSON_CONFIG_HELP = [
    "# python_json_config - مكتبة python_json_config للغة APL",
]

_PYTHON_JSON_CONFIG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_json_config_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_JSON_CONFIG_CONSTS:
        return PYTHON_JSON_CONFIG_CONSTS[word]
    if word in PYTHON_JSON_CONFIG_FUNCS:
        return PYTHON_JSON_CONFIG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_JSON_CONFIG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_JSON_CONFIG_TOKEN.sub(_python_json_config_replace, text)
