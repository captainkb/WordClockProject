from wordclock.clock_functions import words_for_time

# test specs:
# test the time to words conversion
class TestTimeToWords:
    def test_time_to_words(self):
        # Test case 1: 12:00 AM
        assert words_for_time(0, 0) == ["IT", "IS", "TWELVE", "OCLOCK", "AM"]

        # Test case 2: 3:15 PM
        assert words_for_time(15, 15) == ["IT", "IS", "QUARTER", "PAST", "THREE", "PM"]

        # Test case 3: 6:30 AM
        assert words_for_time(6, 30) == ["IT", "IS", "HALF", "PAST", "SIX", "AM"]

        # Test case 4: 9:45 PM
        assert words_for_time(21, 45) == ["IT", "IS", "QUARTER", "TO", "TEN", "PM"]
  
        # Test case 5: 10:50 PM
        assert words_for_time(22, 50) == ["IT", "IS", "TEN", "TO", "ELEVEN", "PM"]

        # Test case 6: 1:05 AM
        assert words_for_time(1, 5) == ["IT", "IS", "FIVE", "PAST", "ONE", "AM"]

        # Test case 7: 11:55 PM
        assert words_for_time(23, 55) == ["IT", "IS", "FIVE", "TO", "TWELVE", "PM"]

class TestTimeToWordsEdgeCases:
    def test_edge_cases(self):
        # Test case 1: 12:00 PM
        assert words_for_time(12, 0) == ["IT", "IS", "TWELVE", "OCLOCK", "PM"]

        # Test case 2: 11:59 PM
        assert words_for_time(23, 59) == ["IT", "IS", "FIVE", "TO", "TWELVE", "PM"]

        # Test case 3: 12:01 AM
        assert words_for_time(0, 1) == ["IT", "IS", "TWELVE", "OCLOCK", "AM"]

        # Test case 4: 12:30 PM
        assert words_for_time(12, 30) == ["IT", "IS", "HALF", "PAST", "TWELVE", "PM"]