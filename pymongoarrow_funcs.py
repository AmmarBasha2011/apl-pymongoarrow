"""مولّد تلقائياً — مكتبة pymongoarrow لـ APL.

مكتبة pymongoarrow للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pymongoarrow، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMONGOARROW_FUNCS = {
    "بيمونجورو_أنواع_BSON_يكستينسيون_سكالار": "pymongoarrow.types.BSONExtensionScalar",
    "بيمونجورو_أنواع_BSON_يكستينسيون_سكالار_اس_بي": "pymongoarrow.types.BSONExtensionScalar.as_py",
    "بيمونجورو_أنواع_بيناري_سكالار": "pymongoarrow.types.BinaryScalar",
    "بيمونجورو_أنواع_بيناري_سكالار_اس_بي": "pymongoarrow.types.BinaryScalar.as_py",
    "بيمونجورو_أنواع_بيناري_نوع": "pymongoarrow.types.BinaryType",
    "بيمونجورو_أنواع_بيناري_نوع_إلى_بانداس_دتيب": "pymongoarrow.types.BinaryType.to_pandas_dtype",
    "بيمونجورو_أنواع_جلب_نومبي_نوع": "pymongoarrow.types.get_numpy_type",
    "بيمونجورو_أنواع_ديسيمال_128_سكالار": "pymongoarrow.types.Decimal128Scalar",
    "بيمونجورو_أنواع_ديسيمال_128_سكالار_اس_بي": "pymongoarrow.types.Decimal128Scalar.as_py",
    "بيمونجورو_أنواع_ديسيمال_128_نوع": "pymongoarrow.types.Decimal128Type",
    "بيمونجورو_أنواع_ديسيمال_128_نوع_إلى_بانداس_دتيب": "pymongoarrow.types.Decimal128Type.to_pandas_dtype",
    "بيمونجورو_أنواع_كود_سكالار": "pymongoarrow.types.CodeScalar",
    "بيمونجورو_أنواع_كود_نوع": "pymongoarrow.types.CodeType",
    "بيمونجورو_أنواع_كود_نوع_إلى_بانداس_دتيب": "pymongoarrow.types.CodeType.to_pandas_dtype",
    "بيمونجورو_أنواع_وبجيكت_يد_سكالار": "pymongoarrow.types.ObjectIdScalar",
    "بيمونجورو_أنواع_وبجيكت_يد_نوع": "pymongoarrow.types.ObjectIdType",
    "بيمونجورو_أنواع_وبجيكت_يد_نوع_إلى_بانداس_دتيب": "pymongoarrow.types.ObjectIdType.to_pandas_dtype",
    "بيمونجورو_ابي_اجريجات_ارو_كل": "pymongoarrow.api.aggregate_arrow_all",
    "بيمونجورو_ابي_اجريجات_بانداس_كل": "pymongoarrow.api.aggregate_pandas_all",
    "بيمونجورو_ابي_اجريجات_بولارس_كل": "pymongoarrow.api.aggregate_polars_all",
    "بيمونجورو_ابي_اجريجات_نومبي_كل": "pymongoarrow.api.aggregate_numpy_all",
    "بيمونجورو_ابي_اكتب": "pymongoarrow.api.write",
    "بيمونجورو_ابي_جد_ارو_كل": "pymongoarrow.api.find_arrow_all",
    "بيمونجورو_ابي_جد_بانداس_كل": "pymongoarrow.api.find_pandas_all",
    "بيمونجورو_ابي_جد_بولارس_كل": "pymongoarrow.api.find_polars_all",
    "بيمونجورو_ابي_جد_نومبي_كل": "pymongoarrow.api.find_numpy_all",
    "بيمونجورو_بانداس_أنواع_بانداس_BSON_دتيب": "pymongoarrow.pandas_types.PandasBSONDtype",
    "بيمونجورو_بانداس_أنواع_بانداس_BSON_دتيب_كونستروكت_فروم_نص": "pymongoarrow.pandas_types.PandasBSONDtype.construct_from_string",
    "بيمونجورو_بانداس_أنواع_بانداس_BSON_يكستينسيون_اري": "pymongoarrow.pandas_types.PandasBSONExtensionArray",
    "بيمونجورو_بانداس_أنواع_بانداس_BSON_يكستينسيون_اري_انسخ": "pymongoarrow.pandas_types.PandasBSONExtensionArray.copy",
    "بيمونجورو_بانداس_أنواع_بانداس_BSON_يكستينسيون_اري_خذ": "pymongoarrow.pandas_types.PandasBSONExtensionArray.take",
    "بيمونجورو_بانداس_أنواع_بانداس_BSON_يكستينسيون_اري_نبيتيس": "pymongoarrow.pandas_types.PandasBSONExtensionArray.nbytes",
    "بيمونجورو_بانداس_أنواع_بانداس_BSON_يكستينسيون_اري_يسنا": "pymongoarrow.pandas_types.PandasBSONExtensionArray.isna",
    "بيمونجورو_بانداس_أنواع_بانداس_بيناري": "pymongoarrow.pandas_types.PandasBinary",
    "بيمونجورو_بانداس_أنواع_بانداس_بيناري_اري": "pymongoarrow.pandas_types.PandasBinaryArray",
    "بيمونجورو_بانداس_أنواع_بانداس_بيناري_كونستروكت_اري_نوع": "pymongoarrow.pandas_types.PandasBinary.construct_array_type",
    "بيمونجورو_بانداس_أنواع_بانداس_بيناري_كونستروكت_فروم_نص": "pymongoarrow.pandas_types.PandasBinary.construct_from_string",
    "بيمونجورو_بانداس_أنواع_بانداس_ديسيمال_128": "pymongoarrow.pandas_types.PandasDecimal128",
    "بيمونجورو_بانداس_أنواع_بانداس_ديسيمال_128_اري": "pymongoarrow.pandas_types.PandasDecimal128Array",
    "بيمونجورو_بانداس_أنواع_بانداس_ديسيمال_128_كونستروكت_اري_نوع": "pymongoarrow.pandas_types.PandasDecimal128.construct_array_type",
    "بيمونجورو_بانداس_أنواع_بانداس_كود": "pymongoarrow.pandas_types.PandasCode",
    "بيمونجورو_بانداس_أنواع_بانداس_كود_اري": "pymongoarrow.pandas_types.PandasCodeArray",
    "بيمونجورو_بانداس_أنواع_بانداس_كود_كونستروكت_اري_نوع": "pymongoarrow.pandas_types.PandasCode.construct_array_type",
    "بيمونجورو_بانداس_أنواع_بانداس_وبجيكت_يد": "pymongoarrow.pandas_types.PandasObjectId",
    "بيمونجورو_بانداس_أنواع_بانداس_وبجيكت_يد_اري": "pymongoarrow.pandas_types.PandasObjectIdArray",
    "بيمونجورو_بانداس_أنواع_بانداس_وبجيكت_يد_كونستروكت_اري_نوع": "pymongoarrow.pandas_types.PandasObjectId.construct_array_type",
    "بيمونجورو_ستشيما_ستشيما": "pymongoarrow.schema.Schema",
    "بيمونجورو_ستشيما_ستشيما_إلى_ارو": "pymongoarrow.schema.Schema.to_arrow",
    "بيمونجورو_ستشيما_ستشيما_فروم_ارو": "pymongoarrow.schema.Schema.from_arrow",
    "بيمونجورو_كونتيكست_بي_مونجو_ارو_كونتيكست": "pymongoarrow.context.PyMongoArrowContext",
    "بيمونجورو_كونتيكست_بي_مونجو_ارو_كونتيكست_بروسيس_بسون_تدفق": "pymongoarrow.context.PyMongoArrowContext.process_bson_stream",
    "بيمونجورو_كونتيكست_بي_مونجو_ارو_كونتيكست_فينيش": "pymongoarrow.context.PyMongoArrowContext.finish",
    "بيمونجورو_ليب_بويلدير_ماناجير": "pymongoarrow.lib.BuilderManager",
    "بيمونجورو_ليب_بويلدير_ماناجير_بروسيس_بسون_تدفق": "pymongoarrow.lib.BuilderManager.process_bson_stream",
    "بيمونجورو_ليب_بويلدير_ماناجير_فينيش": "pymongoarrow.lib.BuilderManager.finish",
    "بيمونجورو_ليب_بيناري_بويلدير": "pymongoarrow.lib.BinaryBuilder",
    "بيمونجورو_ليب_بيناري_بويلدير_فينيش": "pymongoarrow.lib.BinaryBuilder.finish",
    "بيمونجورو_ليب_تاريخ_32_بويلدير": "pymongoarrow.lib.Date32Builder",
    "بيمونجورو_ليب_تاريخ_64_بويلدير": "pymongoarrow.lib.Date64Builder",
    "بيمونجورو_ليب_تاريخ_ووقت_بويلدير": "pymongoarrow.lib.DatetimeBuilder",
    "بيمونجورو_ليب_داوبل_بويلدير": "pymongoarrow.lib.DoubleBuilder",
    "بيمونجورو_ليب_دوكومينت_بويلدير": "pymongoarrow.lib.DocumentBuilder",
    "بيمونجورو_ليب_دوكومينت_بويلدير_أضف_فيلد": "pymongoarrow.lib.DocumentBuilder.add_field",
    "بيمونجورو_ليب_دوكومينت_بويلدير_طول": "pymongoarrow.lib.DocumentBuilder.length",
    "بيمونجورو_ليب_دوكومينت_بويلدير_فينيش": "pymongoarrow.lib.DocumentBuilder.finish",
    "بيمونجورو_ليب_ديسيمال_128_بويلدير": "pymongoarrow.lib.Decimal128Builder",
    "بيمونجورو_ليب_ديسيمال_128_بويلدير_فينيش": "pymongoarrow.lib.Decimal128Builder.finish",
    "بيمونجورو_ليب_صحيح_32_بويلدير": "pymongoarrow.lib.Int32Builder",
    "بيمونجورو_ليب_صحيح_64_بويلدير": "pymongoarrow.lib.Int64Builder",
    "بيمونجورو_ليب_قائمة_بويلدير": "pymongoarrow.lib.ListBuilder",
    "بيمونجورو_ليب_قائمة_بويلدير_ألحق_عدد": "pymongoarrow.lib.ListBuilder.append_count",
    "بيمونجورو_ليب_قائمة_بويلدير_فينيش": "pymongoarrow.lib.ListBuilder.finish",
    "بيمونجورو_ليب_كود_بويلدير": "pymongoarrow.lib.CodeBuilder",
    "بيمونجورو_ليب_كود_بويلدير_فينيش": "pymongoarrow.lib.CodeBuilder.finish",
    "بيمونجورو_ليب_منطقي_بويلدير": "pymongoarrow.lib.BoolBuilder",
    "بيمونجورو_ليب_نص_بويلدير": "pymongoarrow.lib.StringBuilder",
    "بيمونجورو_ليب_نول_بويلدير": "pymongoarrow.lib.NullBuilder",
    "بيمونجورو_ليب_وبجيكت_يد_بويلدير": "pymongoarrow.lib.ObjectIdBuilder",
    "بيمونجورو_ليب_وبجيكت_يد_بويلدير_فينيش": "pymongoarrow.lib.ObjectIdBuilder.finish",
    "بيمونجورو_مونكي_باتش_كل": "pymongoarrow.monkey.patch_all",
    "بيمونجورو_نتيجة_ارو_اكتب_نتيجة": "pymongoarrow.result.ArrowWriteResult",
    "بيمونجورو_يرورس_ارو_اكتب_خطأ": "pymongoarrow.errors.ArrowWriteError",
    "بيمونجورو_يرورس_بي_مونجو_ارو_خطأ": "pymongoarrow.errors.PyMongoArrowError",
}

PYMONGOARROW_CONSTS = {
    "بيمونجورو_ابي_MAX_WRITE_BATCH_SIZE": "pymongoarrow.api.MAX_WRITE_BATCH_SIZE",
}

IMPORT_MODULES = ['pymongoarrow', 'pymongoarrow.api', 'pymongoarrow.context', 'pymongoarrow.errors', 'pymongoarrow.lib', 'pymongoarrow.monkey', 'pymongoarrow.pandas_types', 'pymongoarrow.result', 'pymongoarrow.schema', 'pymongoarrow.types']
IMPORT_CHECK = r"(?<![\w.])(?:pymongoarrow)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMONGOARROW_HELP = [
    "# pymongoarrow - مكتبة pymongoarrow للغة APL",
]

_PYMONGOARROW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymongoarrow_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMONGOARROW_CONSTS:
        return PYMONGOARROW_CONSTS[word]
    if word in PYMONGOARROW_FUNCS:
        return PYMONGOARROW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMONGOARROW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMONGOARROW_TOKEN.sub(_pymongoarrow_replace, text)
