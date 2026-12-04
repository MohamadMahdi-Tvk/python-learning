# Example 2
# دکوریتوری پیاده سازی می کنیم، که میاد زمان اجرای یک فانکشن رو برای ما بر میگرداند
# برای این کار، باید ماژول تایم رو داخل پروژه ایمپورت کنیم و سپس تفاضل تایم را در دکوریتور محاسبه می کنیم

from time import time

def speed_test_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = time()
        result = func(*args, **kwargs)
        end_time = time()
        print(f"Time Elapsed: {end_time - start_time}")
        return result
    return wrapper

@speed_test_decorator
def sum_nums_list():
    return sum([x for x in range(50000000)])

sum_nums_list() # Time Elapsed: 3.2914366722106934

@speed_test_decorator
def sum_nums_generator():
    return sum(x for x in range(50000000))

sum_nums_generator() # Time Elapsed: 1.8220438957214355
