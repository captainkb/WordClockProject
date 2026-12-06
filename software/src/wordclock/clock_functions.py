


HOUR_WORDS = {
    1: "ONE",
    2: "TWO",
    3: "THREE",
    4: "FOUR",
    5: "FIVE_HOUR",
    6: "SIX",
    7: "SEVEN",
    8: "EIGHT",
    9: "NINE",
    10: "TEN",
    11: "ELEVEN_HOUR",
}


def words_for_time(hour, minute):
    minute = (minute // 5) * 5
    words = ["IT", "IS"]

    if minute == 0:
        words.append("OCLOCK") 
        display_hour = hour
    else:
        if minute <= 30:
            display_hour = hour
            relation = "PAST"
            spoken_minutes = minute
        else:
            display_hour = (hour + 1) % 24
            relation = "TO"
            spoken_minutes = 60 - minute

        if spoken_minutes == 5:
            words.append("FIVE")
        elif spoken_minutes == 10:
            words.append("TEN")
        elif spoken_minutes == 15:
            words.extend(("A", "QUARTER"))
        elif spoken_minutes == 20:
            words.append("TWENTY")
        elif spoken_minutes == 25:
            words.extend(("TWENTY", "FIVE"))
        elif spoken_minutes == 30:
            words.append("HALF")

        words.append(relation)

    twelve_hour = display_hour % 12
    words.append("TWELVE" if twelve_hour == 0 else HOUR_WORDS[twelve_hour])
    words.append("AM" if hour < 12 else "PM")
    return words