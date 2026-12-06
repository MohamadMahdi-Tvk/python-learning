import os
import time
from pathlib import Path

file_path = Path(__file__).parent

# os.stat
# اطلاعات فایل را برمیگرداند
result = os.stat(f'{file_path}/my_files/doc.txt')
# مثلا تاریخ مدیفاید فایل رو میخواهیم:
print(time.ctime(result.st_mtime)) # Sun Dec  6 11:29:03 2026

# scandir: با این روش هم می توان اطلاعات فایل را مشاهده کرد
result_2 = os.scandir(f'{file_path}/my_files')
for item in result_2:
    print(f'File {item.name}: {time.ctime(item.stat().st_mtime)}')
    
# خروجی:
# File data.csv: Sun Dec  6 11:28:23 2026
# File doc.txt: Sun Dec  6 11:29:03 2026
# File index.html: Sun Dec  6 11:28:46 2026
# File pictures: Sun Dec  6 11:29:24 2026

# همین امکان را برای ماژول پتسلیب هم داریم:
directory = Path(f'{file_path}/my_files')
for item in directory.iterdir():
    print(f'File {item.name}: {time.ctime(item.stat().st_mtime)}')
    
# --------------------------------------------------------------------------------------------------
# ساخت یک فولدر بصورت  درخت مانند، یعنی ساخت فولدر های تودرتو:

os.makedirs(file_path/'outer_folder/inner_folder')
# اگر خواستیم فولدری ایجاد کنیم، که از قبل وجود داشت، ارور میدهد

# ولی پتس هوشمند تر هست، میتوانیم با پارامتر اگزیست اوکی بررسی کنیم
# که اگر ترو بود، دیگه خطای مربوط به وجود داشتن فولدر را نشان ندهد
path = Path('test')
path.mkdir(exist_ok=True)