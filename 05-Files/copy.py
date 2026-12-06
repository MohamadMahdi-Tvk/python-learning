import os
import shutil
from pathlib import Path
file_path = Path(__file__).parent

# copy: باید برایش تعیین کنیم از کجا فایل را پیدا کند و به کجا ببرد یا کپی بگیرد

shutil.copy(f'{file_path}/my_files/data-1.txt', f'{file_path}/new_my_files/new-data-1.txt')

# دو تا دستور برای کپی داریم، چون از کپی معمولی استفاده کردیم متادیتاهاشون باهم فرق دارند، مثل زمان ایجاد و غیره
print(os.stat(f'{file_path}/my_files/data-1.txt'))
print(os.stat(f'{file_path}/new_my_files/new-data-1.txt'))


# copy2: هم کپی می کند، و هم بیشتر متادیتاهای آن فایل هم دقیقا مثل فایل اولی کپی می کند

shutil.copy2(f'{file_path}/my_files/data-02.txt', f'{file_path}/new_my_files/new-data-02.txt')

# الان متادیتای بیشتری یکی هستند
print(os.stat(f'{file_path}/my_files/data-02.txt'))
print(os.stat(f'{file_path}/new_my_files/new-data-02.txt'))

# --------------------------------------------------------------------------------------------------
# copytree
# اگر بخواهیم از یک پوشه بک اپ بگیریم:
shutil.copytree(f'{file_path}/my_files', f'{file_path}/backup')


# پس برای کپی گرفتن از یک فایل از دستورات کپی یا کپی2 استفاده می کنیم
# و برای کپی گرفتن از کل یک فولدر، از کپی تری استفاده می کنیم

# --------------------------------------------------------------------------------------------------
# move: برای انتقال یک فایل
shutil.move(f'{file_path}/my_files/main_data.txt', f'{file_path}/new_my_files/main_data.txt')

# --------------------------------------------------------------------------------------------------
# rename: برای تغییر نام فایل

os.rename(f'{file_path}/new_my_files/main_data.txt', f'{file_path}/new_my_files/main_data_rename.txt')

# میتوان هم زمان که اسمش رو عوض می کنیم، آن را به فولدر دیگری هم ببریم
# os.rename(f'{file_path}/new_my_files/main_data.txt', f'{file_path}/my_files/main_data_rename.txt')