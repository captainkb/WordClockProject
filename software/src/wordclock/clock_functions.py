


try:
    from time import sleep_ms, ticks_add, ticks_diff, ticks_ms
except ImportError:
    from time import monotonic, sleep

    def ticks_ms():
        return int(monotonic() * 1000)

    def ticks_add(now, delay):
        return now + delay

    def ticks_diff(now, deadline):
        return now - deadline

    def sleep_ms(delay):
        sleep(delay / 1000)

from .led_control import (
    POLL_INTERVAL_MS,
    REPEAT_INTERVAL_MS,
    WORD_PULSE_MS,
    show_phrase,
    show_word,
)


HOUR_WORDS = {
    1: "ONE_HOUR",
    2: "TWO_HOUR",
    3: "THREE_HOUR",
    4: "FOUR_HOUR",
    5: "FIVE_HOUR",
    6: "SIX_HOUR",
    7: "SEVEN_HOUR",
    8: "EIGHT_HOUR",
    9: "NINE_HOUR",
    10: "TEN_HOUR",
    11: "ELEVEN_HOUR",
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

    words.append("TWELVE_HOUR" if display_hour == 0 else HOUR_WORDS[display_hour])
    if spoken_minutes == 0:
        words.append("OCLOCK")
    words.append("AM" if hour < 12 else "PM")
    return words



class ClockSequence:
    def __init__(self):
        self.active_words = None
        self.sequence_index = 0
        self.sequence_running = False
        self.next_word_at = 0
        self.next_sequence_at = 0

    def step(self, words, now, ticks_add, ticks_diff):
        if words != self.active_words:
            self.active_words = list(words)
            self.sequence_index = 0
            self.sequence_running = True
            self.next_word_at = now
            self.next_sequence_at = ticks_add(now, REPEAT_INTERVAL_MS)

        if self.sequence_running and ticks_diff(now, self.next_word_at) >= 0:
            if self.sequence_index < len(self.active_words):
                word = self.active_words[self.sequence_index]
                self.sequence_index += 1
                self.next_word_at = ticks_add(now, WORD_PULSE_MS)
                return ("word", word)
            else:
                self.sequence_running = False
                return ("phrase", self.active_words[:])
        elif (
            not self.sequence_running
            and ticks_diff(now, self.next_sequence_at) >= 0
        ):
            self.sequence_index = 0
            self.sequence_running = True
            self.next_word_at = now
            self.next_sequence_at = ticks_add(now, REPEAT_INTERVAL_MS)

        return None


def run_clock(strip, rtc):
    """Run the hardware loop; ClockSequence.step contains the testable logic."""
    sequence = ClockSequence()

    while True:
        rtc_time = rtc.datetime()
        words = words_for_time(rtc_time[4], rtc_time[5])
        action = sequence.step(words, ticks_ms(), ticks_add, ticks_diff)

        if action is not None:
            action_type, payload = action
            if action_type == "word":
                show_word(strip, payload)
            else:
                show_phrase(strip, payload)

        sleep_ms(POLL_INTERVAL_MS)