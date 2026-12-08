from machine import Pin, RTC
import neopixel

from wordclock.clock_functions import run_clock
from wordclock.led_control import LED_COUNT, LED_PIN


strip = neopixel.NeoPixel(Pin(LED_PIN, Pin.OUT), LED_COUNT)
run_clock(strip, RTC())