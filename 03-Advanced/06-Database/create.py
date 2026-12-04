# create => ایجاد یک دیتای جدید برای یک جدول در دیتابیس
# کافیست همین فایل رو یکبار اجرا بگیریم تا دیتا در دیتابیس ذخیره گردد

import sqlite3
from pathlib import Path

file_path = Path(__file__).parent

connection = sqlite3.connect(f"{file_path}/my-database.db")

cursor = connection.cursor()

# افزودن یک آیتم به جدول یوزر:
# sql = """
#     INSERT INTO User VALUES(2, 'alireza', 'karimi', 'alireza@gmail.com')
# """

# افزودن یک آیتم به جدول پروداکت:
# sql = """
#     INSERT INTO Product VALUES(1, 'python course', 2000, 'this is python course')
# """
# cursor.execute(sql) # => برای زمانی که یک آیتم خواستیم اضافه کنیم باید از اگزکیوت استفاده کنیم

# افزودن چندین آیتم به جدول:
sql = """                                                                         
    INSERT INTO Product VALUES(2, 'django course', 3000, 'this is django course');
    INSERT INTO Product VALUES(3, 'sql course', 4000, 'this is sql course');
"""

# اگر چندین آیتم رو همزمان اضافه کرده باشیم، دیگه نمی تونیم از اگزکیوت استفاده کنیم، بلکه باید از اگزکیوت اسکریپت استفاده کنیم
cursor.executescript(sql)

connection.commit()
connection.close()
