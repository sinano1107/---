from heyo import create_hangul, detect_batchim, detect_cho, detect_vowel


def calc_kakokei(stem: str) -> str:
    if stem[-1] != "다":
        raise ValueError("語幹を入力してください")

    vowel = detect_vowel(stem[-2])

    if detect_batchim(stem[-2]):
        if vowel == "ㅏ" or vowel == "ㅗ":
            return stem[:-1] + "았어요"
        else:
            return stem[:-1] + "었어요"
    else:
        if stem[-2:] == "하다":
            return stem[:-2] + "했어요"
        elif vowel == "ㅡ":
            prev_vowel = detect_vowel(stem[-3]) if len(stem) >= 3 else None
            return (
                stem[:-2]
                + create_hangul(
                    detect_cho(stem[-2]),
                    "ㅏ" if prev_vowel == "ㅏ" or prev_vowel == "ㅗ" else "ㅓ",
                    "ㅆ",
                )
                + "어요"
            )
        elif vowel == "ㅗ":
            return stem[:-2] + create_hangul(detect_cho(stem[-2]), "ㅘ", "ㅆ") + "어요"
        elif vowel == "ㅜ":
            return stem[:-2] + create_hangul(detect_cho(stem[-2]), "ㅝ", "ㅆ") + "어요"
        elif vowel == "ㅣ":
            return stem[:-2] + create_hangul(detect_cho(stem[-2]), "ㅕ", "ㅆ") + "어요"
        elif vowel == "ㅚ":
            return stem[:-2] + create_hangul(detect_cho(stem[-2]), "ㅙ", "ㅆ") + "어요"
        elif vowel == "ㅟ" or vowel == "ㅢ":
            return stem[:-1] + "었어요"
        else:
            return (
                stem[:-2]
                + create_hangul(detect_cho(stem[-2]), detect_vowel(stem[-2]), "ㅆ")
                + "어요"
            )


if __name__ == "__main__":
    while True:
        stem = input("[過去形]語幹を入力してください:")
        print(calc_kakokei(stem))
