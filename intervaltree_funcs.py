"""مولّد تلقائياً — مكتبة intervaltree لـ APL.

أشجار الفترات.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية intervaltree، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INTERVALTREE_FUNCS = {
    "انترفال_تري_نود_ل_2": "intervaltree.node.l2",
    "انترفال_تري_نود_نود": "intervaltree.node.Node",
    "انترفال_تري_نود_نود_أضف": "intervaltree.node.Node.add",
    "انترفال_تري_نود_نود_احذف": "intervaltree.node.Node.remove",
    "انترفال_تري_نود_نود_احذف_ينتيرفال_هيلبير": "intervaltree.node.Node.remove_interval_helper",
    "انترفال_تري_نود_نود_اسحب_جريتيست_تشيلد": "intervaltree.node.Node.pop_greatest_child",
    "انترفال_تري_نود_نود_برون": "intervaltree.node.Node.prune",
    "انترفال_تري_نود_نود_برينت_ستروكتور": "intervaltree.node.Node.print_structure",
    "انترفال_تري_نود_نود_تجاهل": "intervaltree.node.Node.discard",
    "انترفال_تري_نود_نود_دروتات": "intervaltree.node.Node.drotate",
    "انترفال_تري_نود_نود_دوّر": "intervaltree.node.Node.rotate",
    "انترفال_تري_نود_نود_ديبث_سكور": "intervaltree.node.Node.depth_score",
    "انترفال_تري_نود_نود_ديبث_سكور_هيلبير": "intervaltree.node.Node.depth_score_helper",
    "انترفال_تري_نود_نود_ريفريش_بالانك": "intervaltree.node.Node.refresh_balance",
    "انترفال_تري_نود_نود_سروتات": "intervaltree.node.Node.srotate",
    "انترفال_تري_نود_نود_سيرتش_بوينت": "intervaltree.node.Node.search_point",
    "انترفال_تري_نود_نود_سيرتش_وفيرلاب": "intervaltree.node.Node.search_overlap",
    "انترفال_تري_نود_نود_سينتير_هيت": "intervaltree.node.Node.center_hit",
    "انترفال_تري_نود_نود_عدد_نوديس": "intervaltree.node.Node.count_nodes",
    "انترفال_تري_نود_نود_فروم_مرتب_ينتيرفالس": "intervaltree.node.Node.from_sorted_intervals",
    "انترفال_تري_نود_نود_فروم_ينتيرفال": "intervaltree.node.Node.from_interval",
    "انترفال_تري_نود_نود_فروم_ينتيرفالس": "intervaltree.node.Node.from_intervals",
    "انترفال_تري_نود_نود_فيريفي": "intervaltree.node.Node.verify",
    "انترفال_تري_نود_نود_كل_تشيلدرين": "intervaltree.node.Node.all_children",
    "انترفال_تري_نود_نود_كل_تشيلدرين_هيلبير": "intervaltree.node.Node.all_children_helper",
    "انترفال_تري_نود_نود_كومبوت_ديبث": "intervaltree.node.Node.compute_depth",
    "انترفال_تري_نود_نود_هيت_برانتش": "intervaltree.node.Node.hit_branch",
    "انترفال_تري_نود_نود_يحتوي_بوينت": "intervaltree.node.Node.contains_point",
    "انترفال_تري_نود_نود_ينيت_فروم_مرتب": "intervaltree.node.Node.init_from_sorted",
    "انترفال_تري_ينتيرفال_ينتيرفال": "intervaltree.interval.Interval",
    "انترفال_تري_ينتيرفال_ينتيرفال_انسخ": "intervaltree.interval.Interval.copy",
    "انترفال_تري_ينتيرفال_ينتيرفال_جت": "intervaltree.interval.Interval.gt",
    "انترفال_تري_ينتيرفال_ينتيرفال_جي": "intervaltree.interval.Interval.ge",
    "انترفال_تري_ينتيرفال_ينتيرفال_ديستانك_إلى": "intervaltree.interval.Interval.distance_to",
    "انترفال_تري_ينتيرفال_ينتيرفال_طول": "intervaltree.interval.Interval.length",
    "انترفال_تري_ينتيرفال_ينتيرفال_لت": "intervaltree.interval.Interval.lt",
    "انترفال_تري_ينتيرفال_ينتيرفال_لي": "intervaltree.interval.Interval.le",
    "انترفال_تري_ينتيرفال_ينتيرفال_مدى_مطابقات": "intervaltree.interval.Interval.range_matches",
    "انترفال_تري_ينتيرفال_ينتيرفال_هل_نول": "intervaltree.interval.Interval.is_null",
    "انترفال_تري_ينتيرفال_ينتيرفال_وفيرلاب_حجم": "intervaltree.interval.Interval.overlap_size",
    "انترفال_تري_ينتيرفال_ينتيرفال_وفيرلابس": "intervaltree.interval.Interval.overlaps",
    "انترفال_تري_ينتيرفال_ينتيرفال_يحتوي_بوينت": "intervaltree.interval.Interval.contains_point",
    "انترفال_تري_ينتيرفال_ينتيرفال_يحتوي_ينتيرفال": "intervaltree.interval.Interval.contains_interval",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري": "intervaltree.intervaltree.IntervalTree",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_أضف": "intervaltree.intervaltree.IntervalTree.add",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_ألحق": "intervaltree.intervaltree.IntervalTree.append",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_ابيندي": "intervaltree.intervaltree.IntervalTree.appendi",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_اتحاد": "intervaltree.intervaltree.IntervalTree.union",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_احذف": "intervaltree.intervaltree.IntervalTree.remove",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_احذف_وفيرلاب": "intervaltree.intervaltree.IntervalTree.remove_overlap",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_احذف_ينفيلوب": "intervaltree.intervaltree.IntervalTree.remove_envelop",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_ادي": "intervaltree.intervaltree.IntervalTree.addi",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_امسح": "intervaltree.intervaltree.IntervalTree.clear",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_انسخ": "intervaltree.intervaltree.IntervalTree.copy",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_بداية": "intervaltree.intervaltree.IntervalTree.begin",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_برينت_ستروكتور": "intervaltree.intervaltree.IntervalTree.print_structure",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_تجاهل": "intervaltree.intervaltree.IntervalTree.discard",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_تشوب": "intervaltree.intervaltree.IntervalTree.chop",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_تقاطع": "intervaltree.intervaltree.IntervalTree.intersection",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_تقاطع_حدّث": "intervaltree.intervaltree.IntervalTree.intersection_update",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_تكرار": "intervaltree.intervaltree.IntervalTree.iter",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_جد_نيستيد": "intervaltree.intervaltree.IntervalTree.find_nested",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_حدّث": "intervaltree.intervaltree.IntervalTree.update",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_ديسكاردي": "intervaltree.intervaltree.IntervalTree.discardi",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_ريموفي": "intervaltree.intervaltree.IntervalTree.removei",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_سبان": "intervaltree.intervaltree.IntervalTree.span",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_سكور": "intervaltree.intervaltree.IntervalTree.score",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_شريحة": "intervaltree.intervaltree.IntervalTree.slice",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_عناصر": "intervaltree.intervaltree.IntervalTree.items",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_عند": "intervaltree.intervaltree.IntervalTree.at",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_فرق": "intervaltree.intervaltree.IntervalTree.difference",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_فرق_حدّث": "intervaltree.intervaltree.IntervalTree.difference_update",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_فروم_توبليس": "intervaltree.intervaltree.IntervalTree.from_tuples",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_فيريفي": "intervaltree.intervaltree.IntervalTree.verify",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_قسّم_وفيرلابس": "intervaltree.intervaltree.IntervalTree.split_overlaps",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_كونتينسي": "intervaltree.intervaltree.IntervalTree.containsi",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_متماثل_فرق": "intervaltree.intervaltree.IntervalTree.symmetric_difference",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_متماثل_فرق_حدّث": "intervaltree.intervaltree.IntervalTree.symmetric_difference_update",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_مدى": "intervaltree.intervaltree.IntervalTree.range",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_ميرج_نيغبورس": "intervaltree.intervaltree.IntervalTree.merge_neighbors",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_ميرج_وفيرلابس": "intervaltree.intervaltree.IntervalTree.merge_overlaps",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_ميرج_يكوالس": "intervaltree.intervaltree.IntervalTree.merge_equals",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_نهاية": "intervaltree.intervaltree.IntervalTree.end",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_هل_يمبتي": "intervaltree.intervaltree.IntervalTree.is_empty",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_وفيرلاب": "intervaltree.intervaltree.IntervalTree.overlap",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_وفيرلابس": "intervaltree.intervaltree.IntervalTree.overlaps",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_وفيرلابس_بوينت": "intervaltree.intervaltree.IntervalTree.overlaps_point",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_وفيرلابس_مدى": "intervaltree.intervaltree.IntervalTree.overlaps_range",
    "انترفال_تري_ينتيرفالتري_ينتيرفال_تري_ينفيلوب": "intervaltree.intervaltree.IntervalTree.envelop",
}

INTERVALTREE_CONSTS = {
}

IMPORT_MODULES = ['intervaltree', 'intervaltree.interval', 'intervaltree.intervaltree', 'intervaltree.node']
IMPORT_CHECK = r"(?<![\w.])(?:intervaltree)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INTERVALTREE_HELP = [
    "# intervaltree - أشجار الفترات",
]

_INTERVALTREE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _intervaltree_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INTERVALTREE_CONSTS:
        return INTERVALTREE_CONSTS[word]
    if word in INTERVALTREE_FUNCS:
        return INTERVALTREE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INTERVALTREE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INTERVALTREE_TOKEN.sub(_intervaltree_replace, text)
