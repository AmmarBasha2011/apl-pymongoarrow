Last updated: 2026-12-06

# مكتبة pymongoarrow للغة APL

مكتبة pymongoarrow للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pymongoarrow`.

## التثبيت

```
عمار مكتبة تحميل pymongoarrow
```

أو من داخل مشروعك:

```apl
استورد pymongoarrow
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pymongoarrow`، فلازم تكون متسطبة:

```
pip install pymongoarrow
```

## الكلمات اللي بتضيفها

**84 عنصراً عربياً** (الدوال: 83، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيمونجورو_أنواع_BSON_يكستينسيون_سكالار` | `pymongoarrow.types.BSONExtensionScalar` | دالة |
| `بيمونجورو_أنواع_BSON_يكستينسيون_سكالار_اس_بي` | `pymongoarrow.types.BSONExtensionScalar.as_py` | دالة |
| `بيمونجورو_أنواع_بيناري_سكالار` | `pymongoarrow.types.BinaryScalar` | دالة |
| `بيمونجورو_أنواع_بيناري_سكالار_اس_بي` | `pymongoarrow.types.BinaryScalar.as_py` | دالة |
| `بيمونجورو_أنواع_بيناري_نوع` | `pymongoarrow.types.BinaryType` | دالة |
| `بيمونجورو_أنواع_بيناري_نوع_إلى_بانداس_دتيب` | `pymongoarrow.types.BinaryType.to_pandas_dtype` | دالة |
| `بيمونجورو_أنواع_جلب_نومبي_نوع` | `pymongoarrow.types.get_numpy_type` | دالة |
| `بيمونجورو_أنواع_ديسيمال_128_سكالار` | `pymongoarrow.types.Decimal128Scalar` | دالة |
| `بيمونجورو_أنواع_ديسيمال_128_سكالار_اس_بي` | `pymongoarrow.types.Decimal128Scalar.as_py` | دالة |
| `بيمونجورو_أنواع_ديسيمال_128_نوع` | `pymongoarrow.types.Decimal128Type` | دالة |
| `بيمونجورو_أنواع_ديسيمال_128_نوع_إلى_بانداس_دتيب` | `pymongoarrow.types.Decimal128Type.to_pandas_dtype` | دالة |
| `بيمونجورو_أنواع_كود_سكالار` | `pymongoarrow.types.CodeScalar` | دالة |
| `بيمونجورو_أنواع_كود_نوع` | `pymongoarrow.types.CodeType` | دالة |
| `بيمونجورو_أنواع_كود_نوع_إلى_بانداس_دتيب` | `pymongoarrow.types.CodeType.to_pandas_dtype` | دالة |
| `بيمونجورو_أنواع_وبجيكت_يد_سكالار` | `pymongoarrow.types.ObjectIdScalar` | دالة |
| `بيمونجورو_أنواع_وبجيكت_يد_نوع` | `pymongoarrow.types.ObjectIdType` | دالة |
| `بيمونجورو_أنواع_وبجيكت_يد_نوع_إلى_بانداس_دتيب` | `pymongoarrow.types.ObjectIdType.to_pandas_dtype` | دالة |
| `بيمونجورو_ابي_اجريجات_ارو_كل` | `pymongoarrow.api.aggregate_arrow_all` | دالة |
| `بيمونجورو_ابي_اجريجات_بانداس_كل` | `pymongoarrow.api.aggregate_pandas_all` | دالة |
| `بيمونجورو_ابي_اجريجات_بولارس_كل` | `pymongoarrow.api.aggregate_polars_all` | دالة |
| `بيمونجورو_ابي_اجريجات_نومبي_كل` | `pymongoarrow.api.aggregate_numpy_all` | دالة |
| `بيمونجورو_ابي_اكتب` | `pymongoarrow.api.write` | دالة |
| `بيمونجورو_ابي_جد_ارو_كل` | `pymongoarrow.api.find_arrow_all` | دالة |
| `بيمونجورو_ابي_جد_بانداس_كل` | `pymongoarrow.api.find_pandas_all` | دالة |
| `بيمونجورو_ابي_جد_بولارس_كل` | `pymongoarrow.api.find_polars_all` | دالة |
| `بيمونجورو_ابي_جد_نومبي_كل` | `pymongoarrow.api.find_numpy_all` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_BSON_دتيب` | `pymongoarrow.pandas_types.PandasBSONDtype` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_BSON_دتيب_كونستروكت_فروم_نص` | `pymongoarrow.pandas_types.PandasBSONDtype.construct_from_string` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_BSON_يكستينسيون_اري` | `pymongoarrow.pandas_types.PandasBSONExtensionArray` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_BSON_يكستينسيون_اري_انسخ` | `pymongoarrow.pandas_types.PandasBSONExtensionArray.copy` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_BSON_يكستينسيون_اري_خذ` | `pymongoarrow.pandas_types.PandasBSONExtensionArray.take` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_BSON_يكستينسيون_اري_نبيتيس` | `pymongoarrow.pandas_types.PandasBSONExtensionArray.nbytes` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_BSON_يكستينسيون_اري_يسنا` | `pymongoarrow.pandas_types.PandasBSONExtensionArray.isna` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_بيناري` | `pymongoarrow.pandas_types.PandasBinary` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_بيناري_اري` | `pymongoarrow.pandas_types.PandasBinaryArray` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_بيناري_كونستروكت_اري_نوع` | `pymongoarrow.pandas_types.PandasBinary.construct_array_type` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_بيناري_كونستروكت_فروم_نص` | `pymongoarrow.pandas_types.PandasBinary.construct_from_string` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_ديسيمال_128` | `pymongoarrow.pandas_types.PandasDecimal128` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_ديسيمال_128_اري` | `pymongoarrow.pandas_types.PandasDecimal128Array` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_ديسيمال_128_كونستروكت_اري_نوع` | `pymongoarrow.pandas_types.PandasDecimal128.construct_array_type` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_كود` | `pymongoarrow.pandas_types.PandasCode` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_كود_اري` | `pymongoarrow.pandas_types.PandasCodeArray` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_كود_كونستروكت_اري_نوع` | `pymongoarrow.pandas_types.PandasCode.construct_array_type` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_وبجيكت_يد` | `pymongoarrow.pandas_types.PandasObjectId` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_وبجيكت_يد_اري` | `pymongoarrow.pandas_types.PandasObjectIdArray` | دالة |
| `بيمونجورو_بانداس_أنواع_بانداس_وبجيكت_يد_كونستروكت_اري_نوع` | `pymongoarrow.pandas_types.PandasObjectId.construct_array_type` | دالة |
| `بيمونجورو_ستشيما_ستشيما` | `pymongoarrow.schema.Schema` | دالة |
| `بيمونجورو_ستشيما_ستشيما_إلى_ارو` | `pymongoarrow.schema.Schema.to_arrow` | دالة |
| `بيمونجورو_ستشيما_ستشيما_فروم_ارو` | `pymongoarrow.schema.Schema.from_arrow` | دالة |
| `بيمونجورو_كونتيكست_بي_مونجو_ارو_كونتيكست` | `pymongoarrow.context.PyMongoArrowContext` | دالة |
| `بيمونجورو_كونتيكست_بي_مونجو_ارو_كونتيكست_بروسيس_بسون_تدفق` | `pymongoarrow.context.PyMongoArrowContext.process_bson_stream` | دالة |
| `بيمونجورو_كونتيكست_بي_مونجو_ارو_كونتيكست_فينيش` | `pymongoarrow.context.PyMongoArrowContext.finish` | دالة |
| `بيمونجورو_ليب_بويلدير_ماناجير` | `pymongoarrow.lib.BuilderManager` | دالة |
| `بيمونجورو_ليب_بويلدير_ماناجير_بروسيس_بسون_تدفق` | `pymongoarrow.lib.BuilderManager.process_bson_stream` | دالة |
| `بيمونجورو_ليب_بويلدير_ماناجير_فينيش` | `pymongoarrow.lib.BuilderManager.finish` | دالة |
| `بيمونجورو_ليب_بيناري_بويلدير` | `pymongoarrow.lib.BinaryBuilder` | دالة |
| `بيمونجورو_ليب_بيناري_بويلدير_فينيش` | `pymongoarrow.lib.BinaryBuilder.finish` | دالة |
| `بيمونجورو_ليب_تاريخ_32_بويلدير` | `pymongoarrow.lib.Date32Builder` | دالة |
| `بيمونجورو_ليب_تاريخ_64_بويلدير` | `pymongoarrow.lib.Date64Builder` | دالة |
| `بيمونجورو_ليب_تاريخ_ووقت_بويلدير` | `pymongoarrow.lib.DatetimeBuilder` | دالة |
| `بيمونجورو_ليب_داوبل_بويلدير` | `pymongoarrow.lib.DoubleBuilder` | دالة |
| `بيمونجورو_ليب_دوكومينت_بويلدير` | `pymongoarrow.lib.DocumentBuilder` | دالة |
| `بيمونجورو_ليب_دوكومينت_بويلدير_أضف_فيلد` | `pymongoarrow.lib.DocumentBuilder.add_field` | دالة |
| `بيمونجورو_ليب_دوكومينت_بويلدير_طول` | `pymongoarrow.lib.DocumentBuilder.length` | دالة |
| `بيمونجورو_ليب_دوكومينت_بويلدير_فينيش` | `pymongoarrow.lib.DocumentBuilder.finish` | دالة |
| `بيمونجورو_ليب_ديسيمال_128_بويلدير` | `pymongoarrow.lib.Decimal128Builder` | دالة |
| `بيمونجورو_ليب_ديسيمال_128_بويلدير_فينيش` | `pymongoarrow.lib.Decimal128Builder.finish` | دالة |
| `بيمونجورو_ليب_صحيح_32_بويلدير` | `pymongoarrow.lib.Int32Builder` | دالة |
| `بيمونجورو_ليب_صحيح_64_بويلدير` | `pymongoarrow.lib.Int64Builder` | دالة |
| `بيمونجورو_ليب_قائمة_بويلدير` | `pymongoarrow.lib.ListBuilder` | دالة |
| `بيمونجورو_ليب_قائمة_بويلدير_ألحق_عدد` | `pymongoarrow.lib.ListBuilder.append_count` | دالة |
| `بيمونجورو_ليب_قائمة_بويلدير_فينيش` | `pymongoarrow.lib.ListBuilder.finish` | دالة |
| `بيمونجورو_ليب_كود_بويلدير` | `pymongoarrow.lib.CodeBuilder` | دالة |
| `بيمونجورو_ليب_كود_بويلدير_فينيش` | `pymongoarrow.lib.CodeBuilder.finish` | دالة |
| `بيمونجورو_ليب_منطقي_بويلدير` | `pymongoarrow.lib.BoolBuilder` | دالة |
| `بيمونجورو_ليب_نص_بويلدير` | `pymongoarrow.lib.StringBuilder` | دالة |
| `بيمونجورو_ليب_نول_بويلدير` | `pymongoarrow.lib.NullBuilder` | دالة |
| `بيمونجورو_ليب_وبجيكت_يد_بويلدير` | `pymongoarrow.lib.ObjectIdBuilder` | دالة |
| `بيمونجورو_ليب_وبجيكت_يد_بويلدير_فينيش` | `pymongoarrow.lib.ObjectIdBuilder.finish` | دالة |
| `بيمونجورو_مونكي_باتش_كل` | `pymongoarrow.monkey.patch_all` | دالة |
| `بيمونجورو_نتيجة_ارو_اكتب_نتيجة` | `pymongoarrow.result.ArrowWriteResult` | دالة |
| `بيمونجورو_يرورس_ارو_اكتب_خطأ` | `pymongoarrow.errors.ArrowWriteError` | دالة |
| `بيمونجورو_يرورس_بي_مونجو_ارو_خطأ` | `pymongoarrow.errors.PyMongoArrowError` | دالة |
| `بيمونجورو_ابي_MAX_WRITE_BATCH_SIZE` | `pymongoarrow.api.MAX_WRITE_BATCH_SIZE` | ثابت |
