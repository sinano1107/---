from kansuusi import senmade
from koyuusuusi import calc_koyuusuusi


def calc_time(time: str) -> str:
    hours, minutes = time.split(":")
    _, hours_str = calc_koyuusuusi(int(hours))
    minutes_str = senmade(int(minutes))

    return "{} 시 {} 분".format(hours_str, minutes_str)


if __name__ == "__main__":
    while True:
        print("[時刻]時刻をコロン区切りで入力してください")
        print(calc_time(input()))
