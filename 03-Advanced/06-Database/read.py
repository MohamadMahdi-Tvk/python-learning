# Read => خواندن دیتا از جداول دیتابیس

import sqlite3
from pathlib import Path

file_path = Path(__file__).parent

connection = sqlite3.connect(f"{file_path}/my-database.db")

cursor = connection.cursor()

# واکشی تمامی اطلاعات داخل جدول پروداکت
# sql = """
#     SELECT * FROM Product
# """

# اگر بخواهیم فقط یک آیتمی رو با یک شرط خاص واکشی کنیم، دستور عوض می شود:
# sql = """
#     SELECT * FROM Product WHERE productId = 1
# """

# هر دستور و شرط دیگری را می توان قرار داد:
sql = """
    SELECT * FROM Product WHERE description LIKE "%python%"
"""

cursor.execute(sql)

# برای نمایش در خروجی کافیست روی کرسر پیمایش کنیم:
for product in cursor:
    print(product)

connection.commit()

connection.close()

