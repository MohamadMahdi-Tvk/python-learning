# Decorator - 2

from functools import wraps

def my_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"function name is: {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@my_decorator
def say_hello(name, family):
    print(f"hello {name} {family}")

say_hello("alireza", "karimi")
print(say_hello.__name__)
print(say_hello.__doc__)
help(say_hello)

# wraps:
# جایی که قرار هست یک دکوریتور رو استفاده کنیم، برای آن رپر حتما از رپز
# برای آن رپر باید استفاده کنیم، تا ماهیت فانکشن ما از بین نرود، و نام آن به درستی نمایش داده شود