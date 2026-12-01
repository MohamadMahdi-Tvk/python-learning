# properties

# روش بهتر برای اینکه دیگه گتر و ستر را پیاده سازی نکنیم
# پراپرتی یک رفتار یا فانکشن هست، بعد از کلمه کلیدی دف
# اسم آن پراپرتی که میخوایم رو قرار می دهیم
# سپس باید از دکوریتور پراپرتی برای آن فانکشن استفاده کنیم
# برای گت و ست باید پراپرتی جداگانه تعریف کنیم

class Person:
    def __init__(self, name, family, age):
        self.name = name
        self.family = family
        if age >= 0:
            self._age = age
        else:
            self._age = 0

    # پراپرتی برای گت کردن:
    @property
    def age(self):
        return self._age

    # پراپرتی برای ست کردن:
    @age.setter  # => ایج برمیگرده به اسم پراپرتی نوع گت؛ یعنی برای آن داریم ستر تعریف میکنیم
    def age(self, value):
        if value >= 0:
            self._age = value
        else:
            raise ValueError('age can not be negative')
        
    # هر نوع پراپرتی را میتوان تغییر کرد؛ مثلا برای نمایش فول نیم:
    @property
    def fullName(self):
        return f"{self.name} {self.family}"
    
    # ولی این یک فانکشن است:
    def showFullName(self):
        return f"{self.name} {self.family}"


mohamadmahdi = Person("mohamadmahdi", "tavakoli", 30)

# نحوه دسترسی به پراپرتی:
print(mohamadmahdi.age)  # 30

# نحوه ست کردن مقدار پراپرتی:
mohamadmahdi.age = 31
print(mohamadmahdi.age)  # 31


print(mohamadmahdi.showFullName()) # mohamadmahdi tavakoli => این یک فانکشن است
print(mohamadmahdi.fullName) # mohamadmahdi tavakoli => این یک پراپرتی است

# حالا به چه دردی می خورد؟
# فرضا اون کاربری که بخواهد به مقدار ایج دسترسی داشته باشد، براساس یک شرایطی
# میتواند مقدار را دریافت کند، یعنی بررسی می کنیم آیا دسترسی دارد که مقدار را
# دریافت کند قبلش چک میکنیم اگر دسترسی داشت برایش برمیگردانیم؛ در غیر اینصورت
# بهش پیام میدیم که دسترسی نداریم
# بنابراین اگر برای ایج سن رو ست کنیم، هوشمند است و میاد ستر را فراخوانی
# و اگر هم فراخوانی اش کنیم، میاد از گتر آن استفاده می کند