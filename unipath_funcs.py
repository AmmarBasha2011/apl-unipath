"""مولّد تلقائياً — مكتبة unipath لـ APL.

مكتبة unipath للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية unipath، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNIPATH_FUNCS = {
    "ونيباث_DEAD_LINKS": "unipath.DEAD_LINKS",
    "ونيباث_DIRS": "unipath.DIRS",
    "ونيباث_DIRS_NO_LINKS": "unipath.DIRS_NO_LINKS",
    "ونيباث_FILES": "unipath.FILES",
    "ونيباث_FILES_NO_LINKS": "unipath.FILES_NO_LINKS",
    "ونيباث_LINKS": "unipath.LINKS",
    "ونيباث_ابستراكتباث_مجرد_مسار": "unipath.abstractpath.AbstractPath",
    "ونيباث_ابستراكتباث_مجرد_مسار_انسيستور": "unipath.abstractpath.AbstractPath.ancestor",
    "ونيباث_ابستراكتباث_مجرد_مسار_تشيلد": "unipath.abstractpath.AbstractPath.child",
    "ونيباث_ابستراكتباث_مجرد_مسار_قسّم_روت": "unipath.abstractpath.AbstractPath.split_root",
    "ونيباث_ابستراكتباث_مجرد_مسار_كومبونينتس": "unipath.abstractpath.AbstractPath.components",
    "ونيباث_ابستراكتباث_مجرد_مسار_نورم": "unipath.abstractpath.AbstractPath.norm",
    "ونيباث_ابستراكتباث_مجرد_مسار_نورم_كاس": "unipath.abstractpath.AbstractPath.norm_case",
    "ونيباث_ابستراكتباث_مجرد_مسار_يسابسولوت": "unipath.abstractpath.AbstractPath.isabsolute",
    "ونيباث_ابستراكتباث_مجرد_مسار_يكسباند": "unipath.abstractpath.AbstractPath.expand",
    "ونيباث_ابستراكتباث_مجرد_مسار_يكسباند_فارس": "unipath.abstractpath.AbstractPath.expand_vars",
    "ونيباث_ابستراكتباث_مجرد_مسار_يكسباند_وسير": "unipath.abstractpath.AbstractPath.expand_user",
    "ونيباث_تولس_فرّغ_مسار": "unipath.tools.dump_path",
    "ونيباث_تولس_قاموس_2_دير": "unipath.tools.dict2dir",
    "ونيباث_مسار_سطّح": "unipath.path.flatten",
    "ونيباث_مسار_مسار": "unipath.path.Path",
    "ونيباث_مسار_مسار_ابسولوت": "unipath.path.Path.absolute",
    "ونيباث_مسار_مسار_اتيم": "unipath.path.Path.atime",
    "ونيباث_مسار_مسار_احذف": "unipath.path.Path.remove",
    "ونيباث_مسار_مسار_اقرأ_لينك": "unipath.path.Path.read_link",
    "ونيباث_مسار_مسار_اقرأ_ملف": "unipath.path.Path.read_file",
    "ونيباث_مسار_مسار_اكتب_لينك": "unipath.path.Path.write_link",
    "ونيباث_مسار_مسار_اكتب_ملف": "unipath.path.Path.write_file",
    "ونيباث_مسار_مسار_انسخ": "unipath.path.Path.copy",
    "ونيباث_مسار_مسار_انسخ_تري": "unipath.path.Path.copy_tree",
    "ونيباث_مسار_مسار_انسخ_حالة": "unipath.path.Path.copy_stat",
    "ونيباث_مسار_مسار_تشدير": "unipath.path.Path.chdir",
    "ونيباث_مسار_مسار_تشمود": "unipath.path.Path.chmod",
    "ونيباث_مسار_مسار_تشون": "unipath.path.Path.chown",
    "ونيباث_مسار_مسار_حالة": "unipath.path.Path.stat",
    "ونيباث_مسار_مسار_حجم": "unipath.path.Path.size",
    "ونيباث_مسار_مسار_رمتري": "unipath.path.Path.rmtree",
    "ونيباث_مسار_مسار_رمدير": "unipath.path.Path.rmdir",
    "ونيباث_مسار_مسار_ريسولف": "unipath.path.Path.resolve",
    "ونيباث_مسار_مسار_ريل_مسار_إلى": "unipath.path.Path.rel_path_to",
    "ونيباث_مسار_مسار_ريلاتيف": "unipath.path.Path.relative",
    "ونيباث_مسار_مسار_رينام": "unipath.path.Path.rename",
    "ونيباث_مسار_مسار_سام_ملف": "unipath.path.Path.same_file",
    "ونيباث_مسار_مسار_ستاتفس": "unipath.path.Path.statvfs",
    "ونيباث_مسار_مسار_ضبط_تيميس": "unipath.path.Path.set_times",
    "ونيباث_مسار_مسار_كتيم": "unipath.path.Path.ctime",
    "ونيباث_مسار_مسار_كود": "unipath.path.Path.cwd",
    "ونيباث_مسار_مسار_لستات": "unipath.path.Path.lstat",
    "ونيباث_مسار_مسار_ليستدير": "unipath.path.Path.listdir",
    "ونيباث_مسار_مسار_ليكسيستس": "unipath.path.Path.lexists",
    "ونيباث_مسار_مسار_ماك_ريلاتيف_لينك_إلى": "unipath.path.Path.make_relative_link_to",
    "ونيباث_مسار_مسار_متيم": "unipath.path.Path.mtime",
    "ونيباث_مسار_مسار_مكدير": "unipath.path.Path.mkdir",
    "ونيباث_مسار_مسار_موف": "unipath.path.Path.move",
    "ونيباث_مسار_مسار_نيدس_حدّث": "unipath.path.Path.needs_update",
    "ونيباث_مسار_مسار_هاردلينك": "unipath.path.Path.hardlink",
    "ونيباث_مسار_مسار_والك": "unipath.path.Path.walk",
    "ونيباث_مسار_مسار_يسدير": "unipath.path.Path.isdir",
    "ونيباث_مسار_مسار_يسفيل": "unipath.path.Path.isfile",
    "ونيباث_مسار_مسار_يسلينك": "unipath.path.Path.islink",
    "ونيباث_مسار_مسار_يسماونت": "unipath.path.Path.ismount",
    "ونيباث_مسار_مسار_يكسيستس": "unipath.path.Path.exists",
    "ونيباث_يرورس_ديبوج_وارنينج": "unipath.errors.DebugWarning",
    "ونيباث_يرورس_ريكورسيون_خطأ": "unipath.errors.RecursionError",
    "ونيباث_يرورس_ونساف_مسار_خطأ": "unipath.errors.UnsafePathError",
}

UNIPATH_CONSTS = {
}

IMPORT_MODULES = ['unipath', 'unipath.abstractpath', 'unipath.errors', 'unipath.path', 'unipath.tools']
IMPORT_CHECK = r"(?<![\w.])(?:unipath)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNIPATH_HELP = [
    "# unipath - مكتبة unipath للغة APL",
]

_UNIPATH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _unipath_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNIPATH_CONSTS:
        return UNIPATH_CONSTS[word]
    if word in UNIPATH_FUNCS:
        return UNIPATH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNIPATH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNIPATH_TOKEN.sub(_unipath_replace, text)
