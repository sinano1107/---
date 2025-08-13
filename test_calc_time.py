from calc_time import calc_time


data_arr = [
    ("4:25", "네 시 이십오 분"),
    ("7:58", "일곱 시 오십팔 분"),
    ("10:10", "열 시 십 분"),
    ("11:30", "열한 시 삼십 분"),
]

for data in data_arr:
    assert calc_time(data[0]) == data[1]
