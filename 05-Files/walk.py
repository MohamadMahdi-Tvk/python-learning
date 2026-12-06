# walk: مسیری که میگردد و تک تک آدرس ها را پیدا می کند
# خودش بصورت درختی میره تک تک فولدر هایی که وجود دارند رو در مسیر خودش باز می کند و در هر پوشه میگردد دنبال
# پوشه های دیگر و همینطور فایل هایی که داخل آن پوشه وجود دارند

import os
from pathlib import Path
file_path = Path(__file__).parent

for data in os.walk(f'{file_path}/my_files'):
    print(data)

# topdown=False:
# میره از داخلی ترین فولدر ساختار را بر میگرداند؛ یکجورایی از پایین به بالا این کار را می کند
for data in os.walk(f'{file_path}/my_files', topdown=False):
    print(data)