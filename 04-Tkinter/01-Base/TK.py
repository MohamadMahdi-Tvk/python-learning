# GUI: Graphical User Interface (رابط کاربری گرافیکی)
# Tkinter: ابزاری که خود پایتون در کنار خودش دارید و با آن 
# میتوان یک جی یو آی اضافه کرد، این کد ها در هر پلتفرمی کار می کنند
# چون پایتون کراس پلتفرم است

# ایمپورت تمامی امکاناتی که درون کینتر است:
from tkinter import *

# نمونه سازی از کینتر و ایجاد یک روت اصلی
root = Tk()

# تغییر عنوان صفحه
root.title("New Python GUI")

# یک لیبلی در صفحه روت اصلی ایجاد می کنیم:
label = Label(root, text='this is the first label')
# باید مکان قرارگیری لیبل در صفحه را مشخص کنیم:
label.place(x=10, y=50)

# ایجاد یک لیبل دیگر:
label_2 = Label(root, text='this is the second label')
label_2.place(x=10, y=70)

# صفحه را باز می کند، یعنی باعث می شود برنامه اجرا شود:
root.mainloop()