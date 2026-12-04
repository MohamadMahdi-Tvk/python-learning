# یک دکوریتوری ایجاد می کنیم که با استفاده از مقداری که بهش ارسال می کنیم، تصمیم بگیرد که آیا
# آن فانکشن باید اجرا شود یا خیر، برای ارسال یک مقداری به دکوریتور، باید خود دکوریتور باید داخل یک فانکشن دیگری قرار بگیرد
# در اصل ما سه تا فانکشن داریم، یک فانکشن برای گرفتن اطلاعات که در این مثال به اسم شودکوریتور هست، که اصطلاحا
# به آن دکوریتور فکتوری می گویند، و سپس دکوریتور اصلی ما که بهش اینردکوریتور می گن؛ پس فانکشن اول ورودی ایزشو را
# دریافت می کند، یعنی مقداری که قرار هست به خود دکوریتور پاس داده شود، فانکشن دوم، بصورت پیش فرض اسم یا ماهیت
# فانکشن را دریافت می کند، در فانکشن سوم، یعنی رپر، عملیات فانکشن را تحت کنترل درمیاریم، یعنی گفتیم
# اگر ترو بود، فانکشن رو اجرا کند وگرنه یک متن را در خروجی چاپ کند:

from functools import wraps

def show_decorator(is_show):
    def inner_decorator(func):
        @wraps(func)
        def wrapper():
            if is_show:
                func()
            else:
                print("you dont have permission")
        return wrapper
    return inner_decorator

@show_decorator(True)
def go_to_admin_page():
    print("this is admin page")

go_to_admin_page()
# this is admin page => اگر ورودی دکوریتور را ترو قرار دهیم
# you dont have permission => اگر ورودی دکوریتور را فالس قرار دهیم

# --------------------------------------------------------------------------------------------------
# مثال دیگر: اگر نام ارسال شده تعداد کارکتر هایش بیشتر از ده تا بود، یک اروری برگرداند

def check_string_length(characterCount):
    def inner_decorator(func):
        @wraps(func)
        def wrapper(name):
            if len(name) > characterCount:
                # raise ValueError("an error has occurred")
                print("an error has occurred")
            else:
                func(name)
            return func
        return wrapper
    return inner_decorator

@check_string_length(10)
def show_name(name):
    print(name)

show_name("mohammad") # mohammad
show_name("mohammadmahdi") # an error has occurred