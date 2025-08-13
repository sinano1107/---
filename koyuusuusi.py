koyuusuusi = {
    1: "하나",
    2: "둘",
    3: "셋",
    4: "넷",
    5: "다섯",
    6: "여섯",
    7: "일곱",
    8: "여덟",
    9: "아홉",
}


def calc_koyuusuusi(number: int):
    if number >= 30:
        raise ValueError("30までの数字を入力してください")

    answer = ""
    zyosuusi_tuki = ""

    if number == 20:
        answer = "스물"
        zyosuusi_tuki = "스무"
    else:
        zyu = number // 10
        ich = number % 10

        if zyu == 1:
            answer += "열"
            zyosuusi_tuki = answer
        elif zyu == 2:
            answer += "스물"
            zyosuusi_tuki += answer if ich != 0 else "스무"

        if ich > 0:
            if 1 <= ich and ich <= 4:
                if ich == 1:
                    zyosuusi_tuki = answer + "한"
                elif ich == 2:
                    zyosuusi_tuki = answer + "두"
                elif ich == 3:
                    zyosuusi_tuki = answer + "세"
                elif ich == 4:
                    zyosuusi_tuki = answer + "네"
                answer += koyuusuusi.get(ich)
            else:
                answer += koyuusuusi.get(ich)
                zyosuusi_tuki = answer

    return (answer, zyosuusi_tuki)


if __name__ == "__main__":
    while True:
        print("[固有数詞]数字を入力してください")
        number = int(input())

        try:
            answer, zyosuusi_tuki = calc_koyuusuusi(number)
        except ValueError as e:
            print(e)
            continue

        print("原型: {}".format(answer))
        print("助数詞付き: {}".format(zyosuusi_tuki))
        print("\t{}時: {}".format(number, zyosuusi_tuki + " 시"))
        print("\t{}時間: {}".format(number, zyosuusi_tuki + " 시간"))

        print()

        print("\t{}個: {}".format(number, zyosuusi_tuki + " 개"))
        print("\t{}人: {}".format(number, zyosuusi_tuki + " 명"))
        print("\t{}歳: {}".format(number, zyosuusi_tuki + " 살"))
        print("\t{}冊: {}".format(number, zyosuusi_tuki + " 권"))
        print("\t{}枚: {}".format(number, zyosuusi_tuki + " 장"))
        print("\t{}匹: {}".format(number, zyosuusi_tuki + " 마리"))
