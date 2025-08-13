from kansuusi import calc_kansuusi


data_arr = [
    (11, "십일"),
    (16, "십육"),
    (21, "이십일"),
    (543, "오백사십삼"),
    (6805, "육천팔백오"),
    (319700, "삼십일만 구천칠백"),
    (11100, "만 천백"),
    (15000, "만 오천"),
    (647800, "육십사만 칠천팔백"),
    (253, "이백오십삼"),
]


def test_kansuusi():
    for data in data_arr:
        assert calc_kansuusi(data[0]) == data[1]
