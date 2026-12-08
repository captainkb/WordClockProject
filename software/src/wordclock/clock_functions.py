


HOUR_WORDS = {
    1: "ONE",
    2: "TWO",
    3: "THREE",
    4: "FOUR",
    5: "FIVE",
    6: "SIX",
    7: "SEVEN",
    8: "EIGHT",
    9: "NINE",
    10: "TEN",
    11: "ELEVEN",
}

MINUTE_WORDS = {
    5: "FIVE",
    10: "TEN",
    15: "QUARTER",
    20: "TWENTY",
    30: "HALF"
}


def words_for_time(hour, minute):
    minute = (minute // 5) * 5
    words = ["IT", "IS"]
    spoken_minutes = minute
    display_hour = hour % 12

    if spoken_minutes in MINUTE_WORDS:
        words.append(MINUTE_WORDS[spoken_minutes])
        words.append("PAST")
    elif spoken_minutes > 30:
        words.append(MINUTE_WORDS[60 - spoken_minutes])
        display_hour = (display_hour + 1) % 12
        words.append("TO")       

    words.append("TWELVE" if display_hour == 0 else HOUR_WORDS[display_hour])
    if spoken_minutes == 0:
        words.append("OCLOCK")
    words.append("AM" if hour < 12 else "PM")
    return words

