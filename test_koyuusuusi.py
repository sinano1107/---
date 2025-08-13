data_arr = [
    (12, "열둘", "열두"),
    (18, "열여덟", "열여덟"),
    (19, "열아홉", "열아홉"),
    (27, "스물일곱", "스물일곱"),
    (26, "스물여섯", "스물여섯"),
    (21, "스물하나", "스물한"),
    (20, "스물", "스무"),
    (5, "다섯", "다섯"),
    (13, "열셋", "열세"),
    (7, "일곱", "일곱"),
    (10, "열", "열"),
    (11, "열하나", "열한"),
]


def test_koyuusuusi():
    from koyuusuusi import calc_koyuusuusi

    for data in data_arr:
        genkei, zyosuusi_tuki = calc_koyuusuusi(data[0])
        assert genkei == data[1] and zyosuusi_tuki == data[2]
