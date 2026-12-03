# ارسال یک فانکشن به فانکشن دیگر:

# ما می توانیم یک فانکشنی را به عنوان یک پارامتر ورودی، به یک فانکشن دیگر ارسال کنیم:

from random import choice


def sum(number, func):
    total = 0
    for num in range(1, number + 1):
        # => اینجا گفتیم اون فانکشنی که قرار هست ارسال شود رو اجرا کند
        total += func(num)
    return total


def square(x):
    return x * x


# در ارسال فانکشن به فانکشن دیگر، دیگر پرانتز قرار نمی دهیم، بلکه میایم رفرنس آن فانکشن رو برایش ارسال می کنیم
print(sum(5, square))  # 1 + 4 + 9 + 16 + 25 = 55

# --------------------------------------------------------------------------------------------------
# فانکشن های تودرتو:

# ما می توانیم داخل یک فانکشن، یک فانکشن دیگری را تعریف کنیم و داخلش فراخوانی کنیم
# و آن فانکشن درونی را فقط درون خود فانکشن اصلی دسترسی داریم:


def greet(person):
    def get_mood():
        msg = choice(('hello there ', 'go away ', 'goodbye '))
        return msg

    result = get_mood() + person
    return result

print(greet('mohammad'))


# می توان حتی خود فانکشن درونی را ریترن کرد، یعنی وقتی فانکشن گریت2 فراخوانی میشود
# یک فانکشن دیگر را بر میگرداند:
def greet_2():
    def get_mood():
        msg = choice(('hello there ', 'go away ', 'goodbye '))
        return msg
    return get_mood

res = greet_2()
# برای اینکه بتوانیم ازش اجرا بگیریم باید برای متغییری که ایجاد کرده ایم پرانتز باز و بسته را قرار دهیم:
print(res())

# اگر فانکشن ورودی هم داشته باشد، ما در فانکشن درونی، به آن دسترسی داریم:
def greet_3(person):
    def get_mood():
        msg = choice(('hello there ', 'go away ', 'goodbye '))
        res = msg + person
        return res
    return get_mood

my_res = greet_3('mohamadmahdi')
print(my_res())