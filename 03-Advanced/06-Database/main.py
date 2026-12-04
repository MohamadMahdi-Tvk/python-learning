# Database

# دیتابیس های مختلفی داریم، برای کار خود می توانیم از اسکیولایت استفاده کنیم، برای اینکه متوجه شویم نصب شده یا خیر
# دو تا روش برای اینکه ببینیم اسکیولایت نصب شده یا خیر:
# sqlite3 --version => دستور اول
# python -c "import sqlite3; print(sqlite3.sqlite_version)" => دستور دوم
# اگر ورژن اسکیولایت را برگرداند، یعنی نصب شده است
# خوبی که زبان پایتون داره اینه که اسکیولایت رو در کنار خودش دارد و فقط کافیست آن را ایمپورت کنیم:
import sqlite3
from pathlib import Path

file_path = Path(__file__).parent

# در ابتدا باید یک کانکشنی بین اپلیکیشن و دیتابیس ایجاد کنیم؛ آدرس را بدهیم و اجرا بگیریم، خودش فایل دیتابیس را میسازد:
connection = sqlite3.connect(f"{file_path}/my-database.db")

# برای اعمال این کوئری روی دیتابیس، باید یک کرسر درست کنیم:
cursor = connection.cursor()

# حال برای ایجاد یک جدول، باید یک کوئری ایجاد کنیم
# سه تا دابل کوتیشن برای ایجاد رشته های طولانی هست:
# sql = """
#     CREATE TABLE IF NOT EXISTS User(
#         UserId INTEGER,
#         Name VARCHAR(60),
#         Family VARCHAR(60),
#         Email VARCHAR(60)
#     );
# """

# یک جدول برای محصولات هم ایجاد می کنیم:
sql = """
    CREATE TABLE IF NOT EXISTS Product(
        productId INTEGER,
        productName VARCHAR(60),
        price INTEGER,
        description VARCHAR(60)
    );
"""

# حال باید کوئری را اجرا کنیم:
cursor.execute(sql)

# حال به کانکشن باید بگیم دستوراتی که دادیم رو کامیت کند
# کد هایی که مینویسیم، تا زمانی که کامیت را اجرا نکنیم، روی دیتابیس اعمال نمی شود
connection.commit()

# وقتی کارمان تمام شد، کانکشن باید بسته شود:
connection.close()

# باز کردن جداول اسکیولایت در ویژوال استدیو کد:
# SQLite => این افزونه را باید نصب کنیم
# سپس کلید های کنترل + شیفت + پی را زده و سپس عبارت زیر رو تایپ میکنیم و اینتر می کنیم:
# SQLite: Open Database
# سپس فایل دیتابیس مورد نظر را انتخاب می کنیم