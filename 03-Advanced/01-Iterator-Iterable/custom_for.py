# شبیه سازی عملیات درونی که برای حلقه فور اتفاق میفتد

def my_for(iterable):
    iterator = iter(iterable)
    while True:
        try:
            print(next(iterator))
        except StopIteration:
            break


numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

my_for(numbers)

# میتونیم برای فانکشن حلقه مایفور، یک فانکشن هم ارسال کنیم، که فقط پرینت نگیرد و هر
# عملیاتی که مد نظر ما هست رو انجام دهد، یعنی در ورودی دوم فانکشن، اگر پرینت رو ارسال کنیم
# میاد پرینت می کند، اگر یک فانکشن دیگر ارسال کنیم، آن را اجرا می کند:

def my_for_2(iterable, func):
    iterator = iter(iterable)
    while True:
        try:
            thing = next(iterator)
        except StopIteration:
            break
        else:
            func(thing)


numbers_2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# اینجا پرینت رو برایش ارسال میکنیم تا آن ها را چاپ کند:
my_for_2(numbers_2, print)

# یک فانکشن برای توان 2 میسازیم، برای اینکه به ورودی دوم فانکشن مایفور2 پاس بدیم:


def square(num):
    print(num ** 2)

# حالا فانکشن اسکور رو به مایفور2 میدیم تا آیتم های لیست را به توان 2 برساند:
my_for_2(numbers_2, square)
