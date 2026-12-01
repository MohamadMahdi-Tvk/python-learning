# Class Attributes:
# در پایتون، به متغیرهایی که مستقیماً داخل بدنه کلاس و خارج از متدهای آن تعریف می‌شوند
# کلاس اتربیوت یا ویژگی های کلاسی می گویند
# در کلاس یوزر زیر، متغییر های اکتیویوزرزکانت، الودیوزرز و لاگداین یوزرز
# کلاس اتربیوت یا ویژگی های کلاسی می گویند

class User:
    # تعریف متغییر مختص کلاس برای شمارش افرادی که اکتیو هستند
    activeUsersCount = 0
    
    # لیستی از کاربران داریم، که فقط این ها اجازه دارند لاگین کنند:
    allowedUsers = ['mohamadmahdi','alireza', 'milad', 'sara', 'iman']
    
    # یک لیستی ایجاد میکنیم برای افرادی که لاگین میکنند داخل این لیست اضافه شوند
    loggedInUsers = []

    def __init__(self, userName, userFamily):
        if userName not in User.allowedUsers:
            raise ValueError(f"{userName} can not login!!")
        self.name = userName
        self.family = userFamily
        # اینجا دیگه از سلف استفاده نمی کنیم، بلکه از اسم خود کلاس استفاده میکنیم
        User.activeUsersCount += 1
        
        User.loggedInUsers.append(userName)
        
        print(f"{self.name} logged in")

    def logOut(self):
        print(f"{self.name} has logged out")
        User.activeUsersCount -= 1
        User.loggedInUsers.remove(self.name)


# تعریف یک اتربیوتی که فقط مختص کلاس باشد، نه نمونه های آن کلاس:
# برای این کار، باید اتربیوت خود را خارج از فانکشن تعریف کنیم
# بطور مثال، یک سیستم چت روم میخوایم پیاده سازی کنیم؛ تعداد کاربرانی
# که الان در سیستم آنلاین هستند رو میخوایم نگهداری کنیم؛ پس یک متغییر داخل کلاس
# ایجاد میکنیم، و در نهایت، به ازای هر نمونه سازی از کلاس ما، یک واحد به
# کانتر ما اضافه شود؛ پس در متد سازنده میایم یک واحد اضافه میکنیم

# حالا یکبار قبل از نمونه سازی، کانت افراد آنلاین رو میگیریم:
print(f"active users: {User.activeUsersCount}")  # active users: 0
print(User.loggedInUsers)

# حالا دو تا نمونه از کلاس ایجاد می کنیم - مثلا دو نفر آنلاین شدند:
mohamadmahdi = User('mohamadmahdi', 'tavakoli')
print(f"active users: {User.activeUsersCount}") 
print(User.loggedInUsers)

alireza = User('alireza', 'karimi')
print(f"active users: {User.activeUsersCount}") 
print(User.loggedInUsers)

# فانکشن لاگوت:
# آن نمونه از کلاس، که این فانکشن را فراخوانی کند، یعنی آن کاربر
# باعث می شود، یک واحد از تعداد افراد آنلاین کم شود:
mohamadmahdi.logOut()  # mohamadmahdi has logged out
print(f"active users: {User.activeUsersCount}")

# اگر کاربری لاگین کند که جزو افراد مجاز نباشد، ارور می دهد، مثلا:
# ehsan = User('ehsan', 'akbari') # ValueError: ehsan can not login!!

print(User.loggedInUsers)

# ما از طریق نمونه کلاس هم به متغییر سطح کلاس دسترسی داریم
# اما اگر آن ها را مقایسه کنیم چه از لحاظ برابری چه از لحاظ رفرنسی
# آنها کاملا با هم برابر هستند:
print(mohamadmahdi.allowedUsers == User.allowedUsers) # True
print(alireza.allowedUsers is User.allowedUsers) # True

# در پایتون وقتی متغییری ایجاد میکنیم، خود پایتون برایش یک آیدی درنظر میگیرد
# با دستور آیدی میتوان آن را مشاهده کرد؛ و در خروجی میبینیم که 
# هر 3 مورد یک آیدی مشترک دارند
print(id(mohamadmahdi.allowedUsers))
print(id(alireza.allowedUsers))
print(id(User.allowedUsers))
# توضیحات اضافی: چون کد ها خط به خط اجرا می شوند و اتربیوت های سطح کلاس
# را ایجاد می کند؛ یعنی به ازای هر نمونه سازی دیگه این ها ایجاد نمی شوند
# چون مربوط به نمونه نیستند و برای خود ساختار کلاس یوزر هستند؛ به همین دلیل
# در نمونه های مختلفی که ایجاد میشوند، آیدی که به ما برمیگرداند یکی هستند
# یعنی به یک نقطه از حافظه اشاره می کنند؛ پس از طریق نمونه ها
# بصورت رفرنس تایپ به متغییر های سطح کلاس دسترسی داریم
# اما این رفتار در زمانی موثر هست و اجرا میشود که ما فقط مقدار را فراخوانی کنیم
# یعنی در مورد زیر میایم از طریق خود یوزر یک نفر جدید به لیست افراد مجاز
# اضافه میکنیم، این عمل، روی نمونه های کلاس هم تاثیر میگذارد و روی آن اعمال میشود:
print(User.allowedUsers)
User.allowedUsers.append('ahmad')
print(User.allowedUsers)
print(mohamadmahdi.allowedUsers)
# پس هر تغییری که روی یوزر اصلی انجام بدیم؛ نمونه هم آن را دریافت می کند
# حالا اگر این کار را برعکس انجام دهیم:
print(User.allowedUsers)
mohamadmahdi.allowedUsers = ['mohammad', 'asghar']
print(mohamadmahdi.allowedUsers)
print(User.allowedUsers)
# ما لیست الویوزرز رو از طریق نمونه تغییر داده ایم، ولی این تغییر
# هیچ تاثیری خود یوزر ندارد 
# پس بصورت کلی اگر کلاس را تغییر دهیم، روی نمونه های تاثیر می گذارد
# اما اگر از طریق نمونه تغییراتی اعمال کنیم، کلاس ما تغییر نمی کند
# مثال خلوت ترش داخل فایل مین.پیوای قرار داده شده است

# --------------------------------------------------------------------------------------------------
# Class Attribute & Instance Attribute

# 1. Class Attribute:
# ویژگی‌ای است که به خود کلاس تعلق دارد و بین تمام نمونه‌های آن مشترک است

# 2. Instance Attribute:
# ویژگی‌ای است که به یک نمونه آبجکت خاص تعلق دارد و معمولا داخل متد اینیت با
# استفاده از سلف تعریف می شود