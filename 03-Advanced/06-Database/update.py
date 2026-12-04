# Update => برای ویرایش یک دیتا از جدول در دیتابیس

import sqlite3
from pathlib import Path

file_path = Path(__file__).parent

connection = sqlite3.connect(f"{file_path}/my-database.db")

cursor = connection.cursor()

sql = """
    UPDATE Product SET productName = "Python Course" WHERE productId = 1
"""

cursor.execute(sql)

connection.commit()

connection.close()