# 漢数詞
kansuusi_dict = {
    1: "일",
    2: "이",
    3: "삼",
    4: "사",
    5: "오",
    6: "육",
    7: "칠",
    8: "팔",
    9: "구",
}


def senmade(number: int):
    if number >= 10000:
        raise ValueError("一万以上の値は入力しないでください")

    sen = number // 1000
    number %= 1000

    hyaku = number // 100
    number %= 100

    zyuu = number // 10
    number %= 10

    answer = ""

    if sen > 0:
        if sen == 1:
            answer += "천"
        else:
            answer += kansuusi_dict.get(sen) + "천"
    if hyaku > 0:
        if hyaku == 1:
            answer += "백"
        else:
            answer += kansuusi_dict.get(hyaku) + "백"
    if zyuu > 0:
        if zyuu == 1:
            answer += "십"
        else:
            answer += kansuusi_dict.get(zyuu) + "십"
    if number > 0:
        answer += kansuusi_dict.get(number)

    return answer


def calc_kansuusi(number: int) -> str:
    man = number // 10000
    number %= 10000

    answer = ""

    if man > 0:
        if man == 1:
            answer += "만 "
        else:
            answer += senmade(man) + "만 "

    if number > 0:
        answer += senmade(number)

    return answer


if __name__ == "__main__":
    while True:
        print("[漢数詞]数字を入力してください")
        number = int(input())

        try:
            kansuusi = calc_kansuusi(number)
        except ValueError as e:
            print(e)
            continue

        print("原型: {}".format(kansuusi))
        print("\t{}年: {}".format(number, kansuusi + " 년"))

        if number == 6:
            tuki = "유"
        elif number == 10:
            tuki = "시"
        else:
            tuki = kansuusi
        print("\t{}月: {}".format(number, tuki + "월"))

        print("\t{}日: {}".format(number, kansuusi + " 일"))
        print("\t{}分: {}".format(number, kansuusi + " 분"))
        print("\t{}ウォン: {}".format(number, kansuusi + " 원"))
        print("\t{}円: {}".format(number, kansuusi + " 엔"))
        print("\t{}階: {}".format(number, kansuusi + " 층"))
        print("\t{}号室: {}".format(number, kansuusi + " 호실"))
