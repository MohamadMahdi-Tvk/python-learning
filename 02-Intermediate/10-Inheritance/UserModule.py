class Person:
    classAttribute = "Class Attribute in Person Class"
    
    def __init__(self, name, family, age):
        self.name = name
        self.family = family
        self.age = age
        self._mypriva = "this is for private attribute"
    
    def showFullName(self):
        return f"{self.name} {self.family}"
    
    @classmethod
    def showClassAttribute(cls):
        return Person.classAttribute
    
    
# ارث بری در پایتون:
# اگر بخواهیم کلاسی از کلاس دیگر ارث بری کند، کافیست
# جلوی کلاس یک پرانتز باز و بسته قرار داده و داخلش اسم
# آن کلاس والد را قرار بدهیم؛ مثلا یک کلاس فرزند ایجاد میکنیم:
class User(Person):
    pass


mohamadmahdi = Person("mohamadmahdi", "tavakoli", 30)
alireza = User("alireza", "karimi", 6)

print(mohamadmahdi.name) # mohamadmahdi
print(alireza.name) # alireza
print(alireza.showFullName()) # alireza karimi
print(alireza.classAttribute) # Class Attribute in Person Class
print(User.showClassAttribute())

# وقتی کلاسی از کلاس دیگر ارث بری می کند، به تمام رفتار ها و اتربیوت ها و فانکشن های آن کلاس والد
# دسترسی دارید، مثلا در متغییر علیرضا، از یوزر نمونه ایجاد کردیم و 
# چون کلاس یوزر از پرسن ارث بری کرده است، به اتربیوت های کلاس پرسن هم 
# دسترسی داریم و میتونیم از آن نمونه سازی کنیم

# براساس قرارداد، اگر قبل از متغییر از آندراسکور استفاده کنیم، یعنی آن متغییر 
# فقط باید داخل خود کلاس استفاده شود، ولی این صرفا یک قرارداد هست ولی باز میتوان
# از طریق نمونه هم به آن دسترسی داشت:
print(mohamadmahdi._test)
# ولی در کل برای استفاده های داخلی به این روش می توان از آن استفاده کرد