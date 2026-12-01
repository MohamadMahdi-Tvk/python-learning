# __repr__ (representation)
# این یک متد هست که زمانی که خود نمونه را پرینت میکنیم یا استفاده های دیگری میکنیم، این متد فراخوانی
# می شود؛ اگر چیزی برایش ننوشته باشیم، میره و آدرس آن نمونه در حافظه را بر میگرداند
# ولی خودمان میتوانیم آن را بازنویسی کنیم و آن چیزی که میخواهیم را نمایش دهیم

class User:
    def __init__(self, name, family, age):
        self.name = name
        self.family = family
        self.age = age

    def __repr__(self):
        return f"{self.name} {self.family} is {self.age}"


me = User('mohamadmahdi', 'tavakoli', 30)

# در زمانی که متد آرایپی آر را پیاده نکرده ایم، این را نمایش می دهد:
# print(me) # <__main__.User object at 0x000001D64096D490>
# این یعنی یک آبجکتی از یوزر در این آدرس در مموری قرار گرفته است
# ما میتوانیم برای هر نمونه، رفتار نمایش نمونه را تغییر بدهیم
# یعنی کاری کنیم بجای آنکه رفرنس را نمایش دهد، آن چیزی که میخوایم رو نمایش بدیم

# بعد از پیاده سازی فانکشن رپرزنتیشن:
print(me)  # mohamadmahdi tavakoli is 30


# ساخت یک نمونه دیگر از کلاس:
you = User("alireza", "karimi", 6)
print(you) # alireza karimi is 6