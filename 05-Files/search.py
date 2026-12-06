import os
import pathlib

file_path = pathlib.Path(__file__).parent

for file_name in os.listdir(f'{file_path}/my_files'):
    if file_name.endswith('.txt'): # میگرده دنبال فایل هایی که پسوند تی ایکس تی داشته باشند
        print(file_name)
    
# اگر کلمه دیتا داخل اسم فایل بود، بردار بیار:
for file_name in os.listdir(f'{file_path}/my_files'):
    if 'data' in file_name:
        print(file_name)
        

# fnmatch: یک ماژول که میاد اسم و پترن دریافت می کند
# میره چک میکنه آیا اسمی که دادیم از پترن تبعیت می کند یا خیر
import fnmatch

print(fnmatch.fnmatch(f'{file_path}/my_files/data-1.txt', '*.txt')) # True
print(fnmatch.fnmatch(f'{file_path}/my_files/data-1.txt', '*.png')) # False

# از همین دستور داخل حلقه فور می توان استفاده کرد:
for file_name in os.listdir(f'{file_path}/my_files'):
    if fnmatch.fnmatch(file_name, '*.txt'):
        print(file_name)

# میگرده دنبال فایل هایی که در اسمشون عدد دو رقمی باشد
for file_name in os.listdir(f'{file_path}/my_files'):
    if fnmatch.fnmatch(file_name, '*[0-9][0-9]*'):
        print(file_name)
        
# پس با این پترن ها، می توان دنبال فایل هایی که داریم بگردیم

# اما اگر فولدری داخل فولدر دیگری باشد، این پترن روی آن اعمال
# نمی شود؛ برای این کار باید از پکیج گلاب استفاده کنیم
import glob

# در قالب یک لیست، میاد آن مسیری که بهش داده ایم رو براساس پترنی که دادیم، میگیرد
print(glob.glob(f'{file_path}/my_files/*[0-9][0-9]*'))
# ['c:\\mohamadmahdi\\Learning\\python-learning\\05-Files/my_files\\data-02.txt', 'c:\\mohamadmahdi\\Learning\\python-learning\\05-Files/my_files\\data-04.html']

# اگر بخوایم فولدرهای داخلی هم بگردد:
print(glob.glob('./my_files/*/*[0-9][0-9]*', recursive=True))

# اگر خواستیم همه فولدر ها را در مسیر اصلی پروژه بگردد:
print(glob.glob('**/*[0-9][0-9]*', recursive=True))

# روش دیگر استفاده از پتسلیب است:
# from pathlib import Path

# path = Path('./my_files')
# data = path.glob('**/*[0-9][0-9]*')
# print(list(data))