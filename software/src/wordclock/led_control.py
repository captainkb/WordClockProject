#from machine import Pin, RTC #micropython library to command pins on esp32 - real time control  
#import neopixel              #library for the LED strip
#from time import sleep_ms, ticks_add, ticks_diff, ticks_ms #time functions

# the light layout(only the letters section, the numbering are for orientation and are not part of the board):
##########1  2  3  4  5  6  7  8  9  10 11 ##########
###########################################################
#1####### I  T  L  I  S  A  S  A  M  P  M #########
#2####### A  C  Q  U  A  R  T  E  R  D  C #########
#3####### T  W  E  N  T  Y  F  I  V  E  X #########
#4####### H  A  L  F  S  T  E  N  F  T  O #########
#5####### P  A  S  T  E  R  U  N  I  N  E #########
#6####### O  N  E  S  I  X  T  H  R  E  E #########
#7####### F  O  U  R  F  I  V  E  T  W  O #########
#8####### E  I  G  H  T  E  L  E  V  E  N #########
#9####### S  E  V  E  N  T  W  E  L  V  E #########
#10###### T  E  N  S  E  O' C  L  O  C  K #########
###################################################
# the commanding of the LEDs is serial
# they are connected in series - the first strip is from LED 1,1 -> 1,11 
# then connected from 1,11 to 2,11, then from 2,11 till 2,1 then soldered to the next row led 3,1 and so on
WORD_LEDS = {
    "IT": [0, 1],
    "IS": [3, 4],
    "AM": [7, 8],
    "PM": [9, 10],
    "A": [11],
    "QUARTER": [19, 18, 17, 16, 15, 14, 13],
    "TWENTY": [22, 23, 24, 25, 26, 27],
    "FIVE": [28, 29, 30, 31, 32],
    "TO": [33, 34],
    "TEN": [38, 37, 36],
    "HALF": [43, 42, 41, 40],
    "PAST": [44, 45, 46, 47],
    "NINE_HOUR": [51, 52, 53, 54],
    "THREE_HOUR": [59, 58, 57, 56, 55],
    "SIX_HOUR": [62, 61, 60],
    "ONE_HOUR": [65, 64, 63],
    "FOUR_HOUR": [66, 67, 68, 69],
    "FIVE_HOUR": [70, 71, 72, 73, 74],
    "TWO_HOUR": [75, 76, 77],
    "ELEVEN_HOUR": [78, 79, 80, 81, 82, 83],
    "EIGHT_HOUR": [84, 85, 86, 87, 88],
    "SEVEN_HOUR": [89, 90, 91, 92, 93],
    "TWELVE_HOUR": [94, 95, 96, 97, 98, 99],
    "TEN_HOUR": [108, 109, 110],
    "OCLOCK": [100, 101, 102, 103, 104, 105],
}



LED_PIN = 16              # GPIO number connected to the command wire of the LED strip
LED_COUNT = 111           # total number of LEDs on the board
LED_COLOR = (20, 20, 20)  
WORD_PULSE_MS = 300        # pulse rate for the words lighting up
REPEAT_INTERVAL_MS = 10000 # repeat interval of the lighting sequence
POLL_INTERVAL_MS = 100


def show_word(strip, word):
    for index in range(LED_COUNT):
        strip[index] = (0, 0, 0)
    for index in WORD_LEDS[word]:
        strip[index] = LED_COLOR
    strip.write()


def show_phrase(strip, words):
    for index in range(LED_COUNT):
        strip[index] = (0, 0, 0)
    for word in words:
        for index in WORD_LEDS[word]:
            strip[index] = LED_COLOR
    strip.write()