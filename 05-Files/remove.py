# remove

# With os:

import os
from pathlib import Path

file_path = Path(__file__).parent

# os.remove: حذف یک فایل
os.remove(f'{file_path}/my_files/data.csv')
# اگر مسیر وجود نداشته باشد، خطا می دهد 
# و می توان از ترای اکسپت برای مدیریت خطا استفاده کرد

# os.unlink: روش دیگر حذف فایل
os.unlink(f'{file_path}/my_files/data.csv')


# حذف با استفاده از پتسلیب که فانکشن آنلینک هم دارد:
# file_path = pathlib.Path('./my_files/index.html')
# file_path.unlink()

# os.rdmir: برای حذف یک فولدر
# os.rmdir('./test/sub_directory')
# این فانکشن، فولدرهایی که خالی باشد را حذف می کند

# همین دستور را داخل پتسلیب هم داریم:
# path = pathlib.Path('./test/sub_directory')
# path.rdmir()

# برای اینکه کل مسیر یا فولدر های درختی حذف شوند
# باید از پکیج زیر استفاده کنیم:
import shutil

# shutil.rmtree('./my_files/pictures') # پوشه تست با محتویاتش کامل پاک می شوند

# برای زمانی کاربرد دارد که در پروژه خود مثل وب اپلیکیشن
# یکسری عکس ها به دلیل حجم کمتر و سراعت بیشتر لود در سایت، تامبنیل شده اند
# گاها لازم داریم، این فایل های تامبنیل رو یکبار از روی سرور پاک کنیم
# که فضای اشغال شده سرور آزاد شود و مجدد عکس ها جنریت شوند، در آنجا یکسری فولدر ها
# به همراه عکس های درونشان را مجبوریم یک پاک کنیم