Last updated: 2026-12-06

# مكتبة unipath للغة APL

مكتبة unipath للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `unipath`.

## التثبيت

```
عمار مكتبة تحميل unipath
```

أو من داخل مشروعك:

```apl
استورد unipath
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `unipath`، فلازم تكون متسطبة:

```
pip install Unipath
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 65، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونيباث_DEAD_LINKS` | `unipath.DEAD_LINKS` | دالة |
| `ونيباث_DIRS` | `unipath.DIRS` | دالة |
| `ونيباث_DIRS_NO_LINKS` | `unipath.DIRS_NO_LINKS` | دالة |
| `ونيباث_FILES` | `unipath.FILES` | دالة |
| `ونيباث_FILES_NO_LINKS` | `unipath.FILES_NO_LINKS` | دالة |
| `ونيباث_LINKS` | `unipath.LINKS` | دالة |
| `ونيباث_ابستراكتباث_مجرد_مسار` | `unipath.abstractpath.AbstractPath` | دالة |
| `ونيباث_ابستراكتباث_مجرد_مسار_انسيستور` | `unipath.abstractpath.AbstractPath.ancestor` | دالة |
| `ونيباث_ابستراكتباث_مجرد_مسار_تشيلد` | `unipath.abstractpath.AbstractPath.child` | دالة |
| `ونيباث_ابستراكتباث_مجرد_مسار_قسّم_روت` | `unipath.abstractpath.AbstractPath.split_root` | دالة |
| `ونيباث_ابستراكتباث_مجرد_مسار_كومبونينتس` | `unipath.abstractpath.AbstractPath.components` | دالة |
| `ونيباث_ابستراكتباث_مجرد_مسار_نورم` | `unipath.abstractpath.AbstractPath.norm` | دالة |
| `ونيباث_ابستراكتباث_مجرد_مسار_نورم_كاس` | `unipath.abstractpath.AbstractPath.norm_case` | دالة |
| `ونيباث_ابستراكتباث_مجرد_مسار_يسابسولوت` | `unipath.abstractpath.AbstractPath.isabsolute` | دالة |
| `ونيباث_ابستراكتباث_مجرد_مسار_يكسباند` | `unipath.abstractpath.AbstractPath.expand` | دالة |
| `ونيباث_ابستراكتباث_مجرد_مسار_يكسباند_فارس` | `unipath.abstractpath.AbstractPath.expand_vars` | دالة |
| `ونيباث_ابستراكتباث_مجرد_مسار_يكسباند_وسير` | `unipath.abstractpath.AbstractPath.expand_user` | دالة |
| `ونيباث_تولس_فرّغ_مسار` | `unipath.tools.dump_path` | دالة |
| `ونيباث_تولس_قاموس_2_دير` | `unipath.tools.dict2dir` | دالة |
| `ونيباث_مسار_سطّح` | `unipath.path.flatten` | دالة |
| `ونيباث_مسار_مسار` | `unipath.path.Path` | دالة |
| `ونيباث_مسار_مسار_ابسولوت` | `unipath.path.Path.absolute` | دالة |
| `ونيباث_مسار_مسار_اتيم` | `unipath.path.Path.atime` | دالة |
| `ونيباث_مسار_مسار_احذف` | `unipath.path.Path.remove` | دالة |
| `ونيباث_مسار_مسار_اقرأ_لينك` | `unipath.path.Path.read_link` | دالة |
| `ونيباث_مسار_مسار_اقرأ_ملف` | `unipath.path.Path.read_file` | دالة |
| `ونيباث_مسار_مسار_اكتب_لينك` | `unipath.path.Path.write_link` | دالة |
| `ونيباث_مسار_مسار_اكتب_ملف` | `unipath.path.Path.write_file` | دالة |
| `ونيباث_مسار_مسار_انسخ` | `unipath.path.Path.copy` | دالة |
| `ونيباث_مسار_مسار_انسخ_تري` | `unipath.path.Path.copy_tree` | دالة |
| `ونيباث_مسار_مسار_انسخ_حالة` | `unipath.path.Path.copy_stat` | دالة |
| `ونيباث_مسار_مسار_تشدير` | `unipath.path.Path.chdir` | دالة |
| `ونيباث_مسار_مسار_تشمود` | `unipath.path.Path.chmod` | دالة |
| `ونيباث_مسار_مسار_تشون` | `unipath.path.Path.chown` | دالة |
| `ونيباث_مسار_مسار_حالة` | `unipath.path.Path.stat` | دالة |
| `ونيباث_مسار_مسار_حجم` | `unipath.path.Path.size` | دالة |
| `ونيباث_مسار_مسار_رمتري` | `unipath.path.Path.rmtree` | دالة |
| `ونيباث_مسار_مسار_رمدير` | `unipath.path.Path.rmdir` | دالة |
| `ونيباث_مسار_مسار_ريسولف` | `unipath.path.Path.resolve` | دالة |
| `ونيباث_مسار_مسار_ريل_مسار_إلى` | `unipath.path.Path.rel_path_to` | دالة |
| `ونيباث_مسار_مسار_ريلاتيف` | `unipath.path.Path.relative` | دالة |
| `ونيباث_مسار_مسار_رينام` | `unipath.path.Path.rename` | دالة |
| `ونيباث_مسار_مسار_سام_ملف` | `unipath.path.Path.same_file` | دالة |
| `ونيباث_مسار_مسار_ستاتفس` | `unipath.path.Path.statvfs` | دالة |
| `ونيباث_مسار_مسار_ضبط_تيميس` | `unipath.path.Path.set_times` | دالة |
| `ونيباث_مسار_مسار_كتيم` | `unipath.path.Path.ctime` | دالة |
| `ونيباث_مسار_مسار_كود` | `unipath.path.Path.cwd` | دالة |
| `ونيباث_مسار_مسار_لستات` | `unipath.path.Path.lstat` | دالة |
| `ونيباث_مسار_مسار_ليستدير` | `unipath.path.Path.listdir` | دالة |
| `ونيباث_مسار_مسار_ليكسيستس` | `unipath.path.Path.lexists` | دالة |
| `ونيباث_مسار_مسار_ماك_ريلاتيف_لينك_إلى` | `unipath.path.Path.make_relative_link_to` | دالة |
| `ونيباث_مسار_مسار_متيم` | `unipath.path.Path.mtime` | دالة |
| `ونيباث_مسار_مسار_مكدير` | `unipath.path.Path.mkdir` | دالة |
| `ونيباث_مسار_مسار_موف` | `unipath.path.Path.move` | دالة |
| `ونيباث_مسار_مسار_نيدس_حدّث` | `unipath.path.Path.needs_update` | دالة |
| `ونيباث_مسار_مسار_هاردلينك` | `unipath.path.Path.hardlink` | دالة |
| `ونيباث_مسار_مسار_والك` | `unipath.path.Path.walk` | دالة |
| `ونيباث_مسار_مسار_يسدير` | `unipath.path.Path.isdir` | دالة |
| `ونيباث_مسار_مسار_يسفيل` | `unipath.path.Path.isfile` | دالة |
| `ونيباث_مسار_مسار_يسلينك` | `unipath.path.Path.islink` | دالة |
| `ونيباث_مسار_مسار_يسماونت` | `unipath.path.Path.ismount` | دالة |
| `ونيباث_مسار_مسار_يكسيستس` | `unipath.path.Path.exists` | دالة |
| `ونيباث_يرورس_ديبوج_وارنينج` | `unipath.errors.DebugWarning` | دالة |
| `ونيباث_يرورس_ريكورسيون_خطأ` | `unipath.errors.RecursionError` | دالة |
| `ونيباث_يرورس_ونساف_مسار_خطأ` | `unipath.errors.UnsafePathError` | دالة |
