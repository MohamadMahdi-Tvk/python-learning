# archive: برای تبدیل به فرمت های زیپ یا رر

import os
from pathlib import Path
import zipfile

file_path = Path(__file__).parent

# ورودی اول، آن فایلی که میخوایم ساخته بشه، ورودی دوم دبلیو، یعنی بصورت رایت شدن
# z = zipfile.ZipFile(f'{file_path}/main.zip', 'w')
# z.write(f'{file_path}/main.py') # میگیم این فایل رو زیپ کن
# z.close()

# z = zipfile.ZipFile(f'{file_path}/main.zip', 'r')
# print(z.filelist)
# z.close()
# [<ZipInfo filename='Projects/Learning/Backend/Python/05-Files/main.py' filemode='-rw-rw-rw-' file_size=2067>]

# extract or extractall: از داخل پایتون هم میتونیم یک فایل رو اکسترکت کنیم
# z = zipfile.ZipFile(f'{file_path}/main.zip', 'r')
# z.extractall(f'{file_path}/extracted')
# z.close()

# یک فولدر هم میتوان زیپ کرد:
# z = zipfile.ZipFile(f'{file_path}/main.zip', 'w')
# z.write(f'{file_path}/my_files')
# z.close()
#
# اما اگر اجرا بگیریم، فقط فولدر رو زیپ کرده و هیچ چیز دیگری داخلش نیست
# برای این کار باید از حلقه ها استفاده کنیم
z = zipfile.ZipFile(f'{file_path}/data.zip', 'w')

for item in os.walk(f'{file_path}/my_files'):
    # print(item)
    root_dir = item[0]
    sub_directories = item[1]
    sub_files = item[2]

    z.write(root_dir)

    for s_d in sub_directories:
        z.write(f'{root_dir}\\{s_d}')

    for f in sub_files:
        z.write(f'{root_dir}\\{f}')

z.close()

# --------------------------------------------------------------------------------------------------
# روش دوم ایجاد آرکایو - روش راحت تر - نیازی به حلقه زدن نیست

import shutil

# ورودی اول اسم فایل زیپ رو بهش میدیم، یعنی با چه اسمی فایل زیپ ایجاد شود
# ورودی دوم نوعش رو تعیین میکنیم که زیپ مد نظر ماست
# ورودی سوم هم پوشه مد نظر را می دهیم که کل پروژه را یکجا زیپ نکند:
shutil.make_archive(f'{file_path}/backup', 'zip', f'{file_path}/my_files')

# unpack_archive => برای آنزیپ کردن فایل ها
shutil.unpack_archive(f'{file_path}/backup.zip', f'{file_path}/extracted')