# os: یک ماژول درونی برای پایتون است
# دستوراتی داخل آن وجود دارد که مهم هستند
import os
from pathlib import Path

# چون کل فایل های آموزشی فولدر بندی هستند، باید مسیر رو بدست بیاریم:
file_path = Path(__file__).parent

# os.mkdir (make directory): برای ما یک فولدر می سازد
# os.makedirs('test') # در روت پروژه فولدر تست ایجاد می شود

# os.listdir: آدرس فولدر را میگیرد و اجزای داخلی آن را بر میگرداند
print(os.listdir(f'{file_path}/my_files'))
# ['data.csv', 'doc.txt', 'index.html', 'pictures']

# os.path.isfile: مسیری که میدهیم بررسی می کند که آیا فایل هست یا خیر
print(os.path.isfile(f'{file_path}/my_files/doc.txt')) # True
print(os.path.isfile(f'{file_path}/my_files/pictures')) # False

# os.path.dir: مسیری که میدهیم بررسی می کند که آیا آن مسیر هست یا خیر
print(os.path.isdir(f'{file_path}/my_files/doc.txt')) # False
print(os.path.isdir(f'{file_path}/my_files/pictures')) # True

# --------------------------------------------------------------------------------------------------
# os.scandir: روش دوم برای نمایش اجزای داخل یک مسیر
result = os.scandir(f'{file_path}/my_files')
for item in result:
    if item.is_file(): # فقط فایل ها را میاورد
        print(item)
for item in result:
    if item.is_dir(): # فقط مسیر ها را میاورد
        print(item)
        
# --------------------------------------------------------------------------------------------------
# from pathlib import Path : روش سوم
# در کل ماژول پتسلیب، دستورات به شدت کامل تری را برای مدیریت فایل ها ارائه کرده است

directory = Path(f'{file_path}/my_files')

for item in directory.iterdir():
    if item.is_file():
        print(item)