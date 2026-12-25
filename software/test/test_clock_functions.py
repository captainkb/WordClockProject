from wordclock.clock_functions import ClockSequence, words_for_time
from wordclock.led_control import REPEAT_INTERVAL_MS, WORD_PULSE_MS


def ticks_add(now, delay):
    return now + delay


def ticks_diff(now, deadline):
    return now - deadline

# test specs:
# test the time to words conversion
class TestTimeToWords:
    def test_time_to_words(self):
        # Test case 1: 12:00 AM
        assert words_for_time(0, 0) == ["IT", "IS", "TWELVE_HOUR", "OCLOCK", "AM"]

        # Test case 2: 3:15 PM
        assert words_for_time(15, 15) == ["IT", "IS", "QUARTER", "PAST", "THREE_HOUR", "PM"]

        # Test case 3: 6:30 AM
        assert words_for_time(6, 30) == ["IT", "IS", "HALF", "PAST", "SIX_HOUR", "AM"]

        # Test case 4: 9:45 PM
        assert words_for_time(21, 45) == ["IT", "IS", "QUARTER", "TO", "TEN_HOUR", "PM"]
  
        # Test case 5: 10:50 PM
        assert words_for_time(22, 50) == ["IT", "IS", "TEN", "TO", "ELEVEN_HOUR", "PM"]

        # Test case 6: 1:05 AM
        assert words_for_time(1, 5) == ["IT", "IS", "FIVE", "PAST", "ONE_HOUR", "AM"]

        # Test case 7: 11:55 PM
        assert words_for_time(23, 55) == ["IT", "IS", "FIVE", "TO", "TWELVE_HOUR", "PM"]

        # Test case 8: 10:10 PM
        assert words_for_time(22, 10) == ["IT", "IS", "TEN", "PAST", "TEN_HOUR", "PM"]

        # Test case 9: 5:00 AM uses the dedicated hour LEDs
        assert words_for_time(5, 0) == ["IT", "IS", "FIVE_HOUR", "OCLOCK", "AM"]

class TestTimeToWordsEdgeCases:
    def test_edge_cases(self):
        # Test case 1: 12:00 PM
        assert words_for_time(12, 0) == ["IT", "IS", "TWELVE_HOUR", "OCLOCK", "PM"]

        # Test case 2: 11:59 PM
        assert words_for_time(23, 59) == ["IT", "IS", "FIVE", "TO", "TWELVE_HOUR", "PM"]

        # Test case 3: 12:01 AM
        assert words_for_time(0, 1) == ["IT", "IS", "TWELVE_HOUR", "OCLOCK", "AM"]

        # Test case 4: 12:30 PM
        assert words_for_time(12, 30) == ["IT", "IS", "HALF", "PAST", "TWELVE_HOUR", "PM"]


class TestClockSequence:
    def test_emits_words_then_phrase_and_repeats(self):
        sequence = ClockSequence()
        words = ["IT", "IS", "ONE_HOUR"]

        assert sequence.step(words, 0, ticks_add, ticks_diff) == ("word", "IT")
        assert sequence.step(words, WORD_PULSE_MS - 1, ticks_add, ticks_diff) is None
        assert sequence.step(words, WORD_PULSE_MS, ticks_add, ticks_diff) == ("word", "IS")
        assert sequence.step(words, WORD_PULSE_MS * 2, ticks_add, ticks_diff) == ("word", "ONE_HOUR")
        assert sequence.step(words, WORD_PULSE_MS * 3, ticks_add, ticks_diff) == ("phrase", words)

        repeat_at = REPEAT_INTERVAL_MS
        assert sequence.step(words, repeat_at, ticks_add, ticks_diff) is None
        assert sequence.step(words, repeat_at, ticks_add, ticks_diff) == ("word", "IT")

    def test_changed_words_restart_the_sequence(self):
        sequence = ClockSequence()
        sequence.step(["IT", "IS", "ONE_HOUR"], 0, ticks_add, ticks_diff)

        assert sequence.step(["IT", "IS", "TWO_HOUR"], WORD_PULSE_MS, ticks_add, ticks_diff) == (
            "word",
            "IT",
        )
        assert sequence.sequence_index == 1