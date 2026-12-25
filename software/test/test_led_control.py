import wordclock.led_control as led_control



class TestLedControl:
    
    def test_show_word(self):
        # Create a mock strip with 106 LEDs
        class MockStrip:
            def __init__(self, num_leds):
                self.num_leds = num_leds
                self.leds = [(0, 0, 0)] * num_leds
                self.write_calls = 0
            def __setitem__(self, index, color):
                self.leds[index] = color

            def show(self):
                pass  # Do nothing for the mock
            def write(self):
                self.write_calls += 1  # Increment the write call count
        strip = MockStrip(led_control.LED_COUNT)

        # Test showing the word "IT"
        led_control.show_word(strip, "IT")
        assert strip.leds[0] == led_control.LED_COLOR
        assert strip.leds[1] == led_control.LED_COLOR
        assert all(color == (0, 0, 0) for color in strip.leds[2:])  # All other LEDs should be off

        # Test showing the word "QUARTER"
        led_control.show_word(strip, "QUARTER")
        for index in led_control.WORD_LEDS["QUARTER"]:
            assert strip.leds[index] == led_control.LED_COLOR

        # Test showing the phrase "IT IS TEN PAST TEN PM" with separate hour LEDs
        phrase = ["IT", "IS", "TEN", "PAST", "TEN_HOUR", "PM"]
        led_control.show_phrase(strip, phrase)
        for word in phrase:
            for index in led_control.WORD_LEDS[word]:
                assert strip.leds[index] == led_control.LED_COLOR
                print(f"LED at index {index} for word '{word}' is correctly set to {led_control.LED_COLOR}.")
                assert index < led_control.LED_COUNT