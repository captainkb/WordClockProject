from wordclock.clock_functions import words_for_time

# test specs:
# test the time to words conversion
class TestTimeToWords:
    def test_time_to_words(self):
        # Test case 1: 12:00 AM
        assert words_for_time(0, 0) == ["IT", "IS", "TWELVE", "OCLOCK", "AM"]

        # Test case 2: 3:15 PM
        assert words_for_time(15, 15) == ["IT", "IS", "A","QUARTER", "PAST", "THREE", "PM"]

        # Test case 3: 6:30 AM
        assert words_for_time(6, 30) == ["IT", "IS", "HALF", "PAST", "SIX", "AM"]

        # Test case 4: 9:45 PM
        assert words_for_time(21, 45) == ["IT", "IS", "A","QUARTER", "TO", "TEN", "PM"]
  
        # Test case 5: 10:50 PM
        assert words_for_time(22, 50) == ["IT", "IS", "TEN", "PAST", "ELEVEN ", "PM"]

