"""
Insertion Sort مع عدّ المقارنات (comparisons) والإزاحات (shifts).

- comparison: كل مرة نقارن فيها key مع عنصر من الجزء المرتّب.
- shift     : كل مرة نحرّك فيها عنصرًا خطوة لليمين لنفتح مكانًا للـ key.
"""

import random


def insertion_sort(arr, verbose=False):
    """يرتّب نسخة من القائمة تصاعديًا، ويعيد (القائمة المرتّبة, المقارنات, الإزاحات)."""
    a = list(arr)
    comparisons = 0
    shifts = 0

    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        while j >= 0:
            comparisons += 1          # نقارن key مع a[j]
            if a[j] > key:
                a[j + 1] = a[j]       # إزاحة لليمين
                shifts += 1
                j -= 1
            else:
                break                 # وجدنا مكان key

        a[j + 1] = key

        if verbose:
            print(f"بعد i={i}: {a}")

    return a, comparisons, shifts


def report(name, arr):
    result, comps, shifts = insertion_sort(arr)
    print(f"{name:<22} n={len(arr):<4} comparisons={comps:<7} shifts={shifts}")
    assert result == sorted(arr), "الترتيب خاطئ!"


if __name__ == "__main__":
    # 1) مثال صغير بخطوات مفصّلة
    data = [5, 2, 4, 6, 1, 3]
    print("القائمة الأصلية:", data)
    result, comps, shifts = insertion_sort(data, verbose=True)
    print("المرتّبة       :", result)
    print(f"المقارنات: {comps} | الإزاحات: {shifts}\n")

    # 2) مقارنة الحالات الثلاث
    n = 100
    print("مقارنة الحالات (best / average / worst):")
    report("Best (sorted)", list(range(n)))
    report("Average (random)", random.sample(range(n), n))
    report("Worst (reversed)", list(range(n, 0, -1)))

    # 3) تجربة بقائمة من المستخدم
    text = input("\nأدخل أرقامًا مفصولة بمسافات (أو Enter للتخطي): ").strip()
    if text:
        nums = [int(x) for x in text.split()]
        result, comps, shifts = insertion_sort(nums, verbose=True)
        print("المرتّبة:", result)
        print(f"المقارنات: {comps} | الإزاحات: {shifts}")
