# Generator Expression
# روش دوم برای ایجاد جنریتور فانکشن هست؛ اگر همان ساختار مربوط به لیست کامپرهنشن را داخل پرانتز قرار دهیم
# ما میتوانیم یک جنریتور ایجاد کنیم

# ایجاد یک جنریتور فانکشن با روش اول:
def nums():
    for num in range(20):
        yield num

g = nums()
print(next(g))
print(next(g))
print(next(g))

# حالا پیاده سازی همین جنریتور را در یک خط انجام می دهیم
myGenerator = (num for num in range(20))
print(myGenerator)  # <generator object <genexpr> at 0x00000261F0591700>
print(next(myGenerator))
print(next(myGenerator))
print(next(myGenerator))

# مثال:

# استفاده از لیست کامپرهنشن:
print(sum([num for num in range(200)])) # 19900

# میتوانیم بجای لیست کامپرهنشن، از جنریتور اکسپرشن استفاده کنیم:
print(sum((num for num in range(200)))) # 19900

# فرق این دو باهم این هست که در جنریتور اکسپرشن، دیتا یکباره لود نمی شود، ولی در لیست کامپرهنشن دیتا یکباره لود می شود
# پس اگر قرار هست با دیتای حجیمی کار کنیم، بهتر هست از جنریتور اکسپرشن استفاده کنیم:
print(sum((num for num in range(100000000)))) # 4999999950000000