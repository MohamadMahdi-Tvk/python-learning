# تغییرات متغییر های سطح کلاس از طریق خود کلاس و از طریق نمونه های کلاس

class Person:
    users = ['mohammad', 'milad']

    def __init__(self, name):
        self.name = name


me = Person('mohammad')

# اگر از طریق کلاس متغییر را تغییر دهیم، این تغییر هم روی
# کلاس و هم روی نمونه ی کلاس تاثیر می گذارد
print(Person.users)  # ['mohammad', 'milad']
Person.users = ['sara']  # اینجا یوزرز رو از طریق خود کلاس تغییر دادیم
print(me.users)  # ['sara']

# اما بر عکس آن، این اتفاق رخ نمی دهد، و اگر از طریق نمونه، کلاس اتربیوت را تغییر دهیم
# تغییرات روی آن کلاس اصلی اعمال نمی شود؛ و تغییر فقط برای آن نمونه اعمال میشود
# و نه برای کلاس اصلی یوزر
print(Person.users)  # ['mohammad', 'milad']
print(me.users)  # ['mohammad', 'milad']
me.users = ['mostafa']
print(Person.users)  # ['mohammad', 'milad']

