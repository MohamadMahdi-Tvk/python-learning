# Module - Part 3

# کار با ماژول پایفیگلت:
# این ماژول برای این هست که در ترمینال بتوانیم متن های زیبایی نمایش دهیم
# این موارد در خیلی جاها استفاده می شود و به آن ها اسکی آرت گفته میشود

# دستور نصب این ماژول در پیپ:
# python -m pip install pyfiglet

import pyfiglet
from termcolor2 import colored

# حالت عادی برای نمایش یک متن
print("Python Practice")

# در حالت استفاده از ماژول پایفیگلت:
print(pyfiglet.figlet_format("Python Practice"))

# --------------------------------------------------------------------------------------------------
# مثال: یک رنگ و یک متن از کاربر می گیریم و با همان رنگ متن را نمایش میدهیم

valid_colors = ("red", "green", "blue", "cyan", "yellow", "magenta")


def print_art(color, message):
    if color not in valid_colors:
        color = "red"
    ascii_art = pyfiglet.figlet_format(message)
    ascii_art = colored(ascii_art, color=color)
    print(ascii_art)


message = input('what would you like to print? ')
color = input('what color? ')

print_art(color, message)
