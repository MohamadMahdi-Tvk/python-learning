class Person:
    def __init__(self, name, family, age):
        self.name = name
        self.family = family
        if age >= 0:
            self._age = age
        else:
            self._age = 0
            
    # getter function:
    def get_age(self):
        return self._age
        
    # setter function:
    def set_age(self, ageValue):
        if ageValue >= 0:
            self._age = ageValue
        else:
            raise ValueError('age can not be negative')
            

alireza = Person('alireza', 'karimi', 5)

# در متد ست، اومدیم بررسی کردیم، که سن کاربر باید بالاتر
# از صفر باشد، و در آن صورت ست شود، ما در حالت عادی
# میتوانستیم به این صورت سن را ست کنیم:
# alireza.age  = -10
# ولی ما اومدیم یکه متد ستر به اسم ست ایج درست کردیم و مسئولیت
# تغییر سن را به آن سپردیم، و یک متن گتر تعریف کردیم که 
# مسئولیت برگرداندن یک سن، به عهده ی این متد است:
print(alireza.get_age()) # 5
alireza.set_age(6)
print(alireza.get_age()) # 6

# توضیحات:
# دو تا رفتار داریم که یکیش برگرداندن سن هست
# یکی داریم به اسم ست ایج، که مقدار را دریافت می کند
# بررسی می کند که اگر بزرگتر از 0 بود، سن ست شود
