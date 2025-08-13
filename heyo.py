def detect_batchim(char: str) -> bool:
    # Unicodeでのハングルの範囲チェック
    if "가" <= char <= "힣":
        unicode_value = ord(char) - ord("가")
        jongseong_index = unicode_value % 28
        return jongseong_index != 0
    else:
        raise ValueError("入力がハングルではありません")


def detect_vowel(char: str) -> str:
    # ハングル中声（母音）のUnicodeリスト
    vowels = [
        "ㅏ",
        "ㅐ",
        "ㅑ",
        "ㅒ",
        "ㅓ",
        "ㅔ",
        "ㅕ",
        "ㅖ",
        "ㅗ",
        "ㅘ",
        "ㅙ",
        "ㅚ",
        "ㅛ",
        "ㅜ",
        "ㅝ",
        "ㅞ",
        "ㅟ",
        "ㅠ",
        "ㅡ",
        "ㅢ",
        "ㅣ",
    ]

    # Unicodeでのハングルの範囲チェック
    if "가" <= char <= "힣":
        unicode_value = ord(char) - ord("가")
        jungseong_index = (unicode_value // 28) % 21  # 中声のインデックスを計算
        vowel = vowels[jungseong_index]  # 中声を取得
        return vowel
    else:
        raise ValueError("入力がハングルではありません")


def detect_cho(char: str) -> str:
    chosungs = [
        "ㄱ",
        "ㄲ",
        "ㄴ",
        "ㄷ",
        "ㄸ",
        "ㄹ",
        "ㅁ",
        "ㅂ",
        "ㅃ",
        "ㅅ",
        "ㅆ",
        "ㅇ",
        "ㅈ",
        "ㅉ",
        "ㅊ",
        "ㅋ",
        "ㅌ",
        "ㅍ",
        "ㅎ",
    ]

    # Unicodeでのハングルの範囲チェック
    if "가" <= char <= "힣":
        unicode_value = ord(char) - ord("가")

        # 初声（cho）を特定
        chosung_index = unicode_value // (21 * 28)
        chosung = chosungs[chosung_index]
        return chosung
    else:
        raise ValueError("入力がハングルではありません")


def create_hangul(cho: str, jung: str, jong: str = None):
    # 初声,中声,終声のリスト
    chosungs = [
        "ㄱ",
        "ㄲ",
        "ㄴ",
        "ㄷ",
        "ㄸ",
        "ㄹ",
        "ㅁ",
        "ㅂ",
        "ㅃ",
        "ㅅ",
        "ㅆ",
        "ㅇ",
        "ㅈ",
        "ㅉ",
        "ㅊ",
        "ㅋ",
        "ㅌ",
        "ㅍ",
        "ㅎ",
    ]
    jungsungs = [
        "ㅏ",
        "ㅐ",
        "ㅑ",
        "ㅒ",
        "ㅓ",
        "ㅔ",
        "ㅕ",
        "ㅖ",
        "ㅗ",
        "ㅘ",
        "ㅙ",
        "ㅚ",
        "ㅛ",
        "ㅜ",
        "ㅝ",
        "ㅞ",
        "ㅟ",
        "ㅠ",
        "ㅡ",
        "ㅢ",
        "ㅣ",
    ]
    jongsungs = [
        None,
        "ㄱ",
        "ㄲ",
        "ㄳ",
        "ㄴ",
        "ㄵ",
        "ㄶ",
        "ㄷ",
        "ㄹ",
        "ㄺ",
        "ㄻ",
        "ㄼ",
        "ㄽ",
        "ㄾ",
        "ㄿ",
        "ㅀ",
        "ㅁ",
        "ㅂ",
        "ㅄ",
        "ㅅ",
        "ㅆ",
        "ㅇ",
        "ㅈ",
        "ㅊ",
        "ㅋ",
        "ㅌ",
        "ㅍ",
        "ㅎ",
    ]

    cho_index = chosungs.index(cho)
    jung_index = jungsungs.index(jung)
    jong_index = jongsungs.index(jong)  # if jong else 0

    # 初声、中声、終声のインデックス範囲チェック
    if not (0 <= cho_index < 19):
        raise ValueError("初声インデックスは0から18の範囲で指定してください。")
    if not (0 <= jung_index < 21):
        raise ValueError("中声インデックスは0から20の範囲で指定してください。")
    if not (0 <= jong_index < 28):
        raise ValueError("終声インデックスは0から27の範囲で指定してください。")

    # ハングル文字のUnicode値を計算
    unicode_value = 0xAC00 + (cho_index * 21 * 28) + (jung_index * 28) + jong_index
    return chr(unicode_value)


def calc_heyo(stem: str) -> str:
    if stem[-1] != "다":
        raise ValueError("語幹を入力してください")

    vowel = detect_vowel(stem[-2])

    if detect_batchim(stem[-2]):
        if vowel == "ㅏ" or vowel == "ㅗ":
            return stem[:-1] + "아요"
        else:
            return stem[:-1] + "어요"
    else:
        if stem[-2:] == "하다":
            return stem[:-2] + "해요"
        elif vowel == "ㅡ":
            prev_vowel = detect_vowel(stem[-3]) if len(stem) >= 3 else None
            return (
                stem[:-2]
                + create_hangul(
                    detect_cho(stem[-2]),
                    "ㅏ" if prev_vowel == "ㅏ" or prev_vowel == "ㅗ" else "ㅓ",
                )
                + "요"
            )
        elif vowel == "ㅗ":
            return stem[:-2] + create_hangul(detect_cho(stem[-2]), "ㅘ") + "요"
        elif vowel == "ㅜ":
            return stem[:-2] + create_hangul(detect_cho(stem[-2]), "ㅝ") + "요"
        elif vowel == "ㅣ":
            return stem[:-2] + create_hangul(detect_cho(stem[-2]), "ㅕ") + "요"
        elif vowel == "ㅚ":
            return stem[:-2] + create_hangul(detect_cho(stem[-2]), "ㅙ") + "요"
        elif vowel == "ㅟ" or vowel == "ㅢ":
            return stem[:1] + "어요"
        else:
            return stem[:-1] + "요"


if __name__ == "__main__":
    while True:
        stem = input("[ヘヨ体]語幹を入力してください:")
        print(calc_heyo(stem))
