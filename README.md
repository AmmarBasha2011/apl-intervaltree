# مكتبة intervaltree للغة APL

أشجار الفترات. كلمات عربية للغة APL تلف حزمة Python الحقيقية `intervaltree`.

## التثبيت

```
عمار مكتبة تحميل intervaltree
```

أو من داخل مشروعك:

```apl
استورد intervaltree
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `intervaltree`، فلازم تكون متسطبة:

```
pip install intervaltree
```

## الكلمات اللي بتضيفها

**89 عنصراً عربياً** (الدوال: 89، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `انترفال_تري_نود_ل_2` | `intervaltree.node.l2` | دالة |
| `انترفال_تري_نود_نود` | `intervaltree.node.Node` | دالة |
| `انترفال_تري_نود_نود_أضف` | `intervaltree.node.Node.add` | دالة |
| `انترفال_تري_نود_نود_احذف` | `intervaltree.node.Node.remove` | دالة |
| `انترفال_تري_نود_نود_احذف_ينتيرفال_هيلبير` | `intervaltree.node.Node.remove_interval_helper` | دالة |
| `انترفال_تري_نود_نود_اسحب_جريتيست_تشيلد` | `intervaltree.node.Node.pop_greatest_child` | دالة |
| `انترفال_تري_نود_نود_برون` | `intervaltree.node.Node.prune` | دالة |
| `انترفال_تري_نود_نود_برينت_ستروكتور` | `intervaltree.node.Node.print_structure` | دالة |
| `انترفال_تري_نود_نود_تجاهل` | `intervaltree.node.Node.discard` | دالة |
| `انترفال_تري_نود_نود_دروتات` | `intervaltree.node.Node.drotate` | دالة |
| `انترفال_تري_نود_نود_دوّر` | `intervaltree.node.Node.rotate` | دالة |
| `انترفال_تري_نود_نود_ديبث_سكور` | `intervaltree.node.Node.depth_score` | دالة |
| `انترفال_تري_نود_نود_ديبث_سكور_هيلبير` | `intervaltree.node.Node.depth_score_helper` | دالة |
| `انترفال_تري_نود_نود_ريفريش_بالانك` | `intervaltree.node.Node.refresh_balance` | دالة |
| `انترفال_تري_نود_نود_سروتات` | `intervaltree.node.Node.srotate` | دالة |
| `انترفال_تري_نود_نود_سيرتش_بوينت` | `intervaltree.node.Node.search_point` | دالة |
| `انترفال_تري_نود_نود_سيرتش_وفيرلاب` | `intervaltree.node.Node.search_overlap` | دالة |
| `انترفال_تري_نود_نود_سينتير_هيت` | `intervaltree.node.Node.center_hit` | دالة |
| `انترفال_تري_نود_نود_عدد_نوديس` | `intervaltree.node.Node.count_nodes` | دالة |
| `انترفال_تري_نود_نود_فروم_مرتب_ينتيرفالس` | `intervaltree.node.Node.from_sorted_intervals` | دالة |
| `انترفال_تري_نود_نود_فروم_ينتيرفال` | `intervaltree.node.Node.from_interval` | دالة |
| `انترفال_تري_نود_نود_فروم_ينتيرفالس` | `intervaltree.node.Node.from_intervals` | دالة |
| `انترفال_تري_نود_نود_فيريفي` | `intervaltree.node.Node.verify` | دالة |
| `انترفال_تري_نود_نود_كل_تشيلدرين` | `intervaltree.node.Node.all_children` | دالة |
| `انترفال_تري_نود_نود_كل_تشيلدرين_هيلبير` | `intervaltree.node.Node.all_children_helper` | دالة |
| `انترفال_تري_نود_نود_كومبوت_ديبث` | `intervaltree.node.Node.compute_depth` | دالة |
| `انترفال_تري_نود_نود_هيت_برانتش` | `intervaltree.node.Node.hit_branch` | دالة |
| `انترفال_تري_نود_نود_يحتوي_بوينت` | `intervaltree.node.Node.contains_point` | دالة |
| `انترفال_تري_نود_نود_ينيت_فروم_مرتب` | `intervaltree.node.Node.init_from_sorted` | دالة |
| `انترفال_تري_ينتيرفال_ينتيرفال` | `intervaltree.interval.Interval` | دالة |
| `انترفال_تري_ينتيرفال_ينتيرفال_انسخ` | `intervaltree.interval.Interval.copy` | دالة |
| `انترفال_تري_ينتيرفال_ينتيرفال_جت` | `intervaltree.interval.Interval.gt` | دالة |
| `انترفال_تري_ينتيرفال_ينتيرفال_جي` | `intervaltree.interval.Interval.ge` | دالة |
| `انترفال_تري_ينتيرفال_ينتيرفال_ديستانك_إلى` | `intervaltree.interval.Interval.distance_to` | دالة |
| `انترفال_تري_ينتيرفال_ينتيرفال_طول` | `intervaltree.interval.Interval.length` | دالة |
| `انترفال_تري_ينتيرفال_ينتيرفال_لت` | `intervaltree.interval.Interval.lt` | دالة |
| `انترفال_تري_ينتيرفال_ينتيرفال_لي` | `intervaltree.interval.Interval.le` | دالة |
| `انترفال_تري_ينتيرفال_ينتيرفال_مدى_مطابقات` | `intervaltree.interval.Interval.range_matches` | دالة |
| `انترفال_تري_ينتيرفال_ينتيرفال_هل_نول` | `intervaltree.interval.Interval.is_null` | دالة |
| `انترفال_تري_ينتيرفال_ينتيرفال_وفيرلاب_حجم` | `intervaltree.interval.Interval.overlap_size` | دالة |
| `انترفال_تري_ينتيرفال_ينتيرفال_وفيرلابس` | `intervaltree.interval.Interval.overlaps` | دالة |
| `انترفال_تري_ينتيرفال_ينتيرفال_يحتوي_بوينت` | `intervaltree.interval.Interval.contains_point` | دالة |
| `انترفال_تري_ينتيرفال_ينتيرفال_يحتوي_ينتيرفال` | `intervaltree.interval.Interval.contains_interval` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري` | `intervaltree.intervaltree.IntervalTree` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_أضف` | `intervaltree.intervaltree.IntervalTree.add` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_ألحق` | `intervaltree.intervaltree.IntervalTree.append` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_ابيندي` | `intervaltree.intervaltree.IntervalTree.appendi` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_اتحاد` | `intervaltree.intervaltree.IntervalTree.union` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_احذف` | `intervaltree.intervaltree.IntervalTree.remove` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_احذف_وفيرلاب` | `intervaltree.intervaltree.IntervalTree.remove_overlap` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_احذف_ينفيلوب` | `intervaltree.intervaltree.IntervalTree.remove_envelop` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_ادي` | `intervaltree.intervaltree.IntervalTree.addi` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_امسح` | `intervaltree.intervaltree.IntervalTree.clear` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_انسخ` | `intervaltree.intervaltree.IntervalTree.copy` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_بداية` | `intervaltree.intervaltree.IntervalTree.begin` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_برينت_ستروكتور` | `intervaltree.intervaltree.IntervalTree.print_structure` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_تجاهل` | `intervaltree.intervaltree.IntervalTree.discard` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_تشوب` | `intervaltree.intervaltree.IntervalTree.chop` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_تقاطع` | `intervaltree.intervaltree.IntervalTree.intersection` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_تقاطع_حدّث` | `intervaltree.intervaltree.IntervalTree.intersection_update` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_تكرار` | `intervaltree.intervaltree.IntervalTree.iter` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_جد_نيستيد` | `intervaltree.intervaltree.IntervalTree.find_nested` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_حدّث` | `intervaltree.intervaltree.IntervalTree.update` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_ديسكاردي` | `intervaltree.intervaltree.IntervalTree.discardi` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_ريموفي` | `intervaltree.intervaltree.IntervalTree.removei` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_سبان` | `intervaltree.intervaltree.IntervalTree.span` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_سكور` | `intervaltree.intervaltree.IntervalTree.score` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_شريحة` | `intervaltree.intervaltree.IntervalTree.slice` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_عناصر` | `intervaltree.intervaltree.IntervalTree.items` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_عند` | `intervaltree.intervaltree.IntervalTree.at` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_فرق` | `intervaltree.intervaltree.IntervalTree.difference` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_فرق_حدّث` | `intervaltree.intervaltree.IntervalTree.difference_update` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_فروم_توبليس` | `intervaltree.intervaltree.IntervalTree.from_tuples` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_فيريفي` | `intervaltree.intervaltree.IntervalTree.verify` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_قسّم_وفيرلابس` | `intervaltree.intervaltree.IntervalTree.split_overlaps` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_كونتينسي` | `intervaltree.intervaltree.IntervalTree.containsi` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_متماثل_فرق` | `intervaltree.intervaltree.IntervalTree.symmetric_difference` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_متماثل_فرق_حدّث` | `intervaltree.intervaltree.IntervalTree.symmetric_difference_update` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_مدى` | `intervaltree.intervaltree.IntervalTree.range` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_ميرج_نيغبورس` | `intervaltree.intervaltree.IntervalTree.merge_neighbors` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_ميرج_وفيرلابس` | `intervaltree.intervaltree.IntervalTree.merge_overlaps` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_ميرج_يكوالس` | `intervaltree.intervaltree.IntervalTree.merge_equals` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_نهاية` | `intervaltree.intervaltree.IntervalTree.end` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_هل_يمبتي` | `intervaltree.intervaltree.IntervalTree.is_empty` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_وفيرلاب` | `intervaltree.intervaltree.IntervalTree.overlap` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_وفيرلابس` | `intervaltree.intervaltree.IntervalTree.overlaps` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_وفيرلابس_بوينت` | `intervaltree.intervaltree.IntervalTree.overlaps_point` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_وفيرلابس_مدى` | `intervaltree.intervaltree.IntervalTree.overlaps_range` | دالة |
| `انترفال_تري_ينتيرفالتري_ينتيرفال_تري_ينفيلوب` | `intervaltree.intervaltree.IntervalTree.envelop` | دالة |
