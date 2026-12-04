# file

from pathlib import Path

# مشخص کردن مسیر فایل:
file_path = Path(__file__).parent / "text.txt"

# open:
# برای باز کردن یک فایل متنی میتوان از دستور اپن استفاده کرد
text_file = open(file_path)

print(text_file)
# <_io.TextIOWrapper name='d:\\Projects\\Learning\\Backend\\Python\\03-Advanced\\04-File\\text.txt' mode='r' encoding='cp1252'>
# mode='r' => r:read => یعنی می توان محتویات داخل فایل رو بخونیم

# read: خواندن فایل
print(text_file.read())
# Hello
# This is Python Course
# اگر دوباره از رید استفاده کنیم، دیگه دوبار متن رو نمایش نمیدهد؛ به این دلیل که در فایل های متنی، یک مبحثی داریم به اسم کرسر
# یعنی متن داخل فایل رو ایندکس به ایندکس میخونه و میره جلو، به انتها که می رسه متوقف میشود
# سری بعدی که میگیم فایل رو بخون، کرسر به انتها رسیده و چیزی بعدش نیست، پس دیگه چیزی پرینت نمی کند
# اگر بخواهیم این اتفاق نیفتند، و با هر بار پرینت، متن چاپ شود باید فانکشن سیک رو برایش فراخوانی کنیم، اگر ورودی صفر رو برایش
# در نظر بگیریم، یعنی وقتی کرسر به انتها رسید، فانکشن سیک باعث میشود کرسر به ایندکس صفر برگردد یعنی اول متن
print(text_file.read()) # اینجا یکبار میخواند
text_file.seek(0) # اینجا کرسر برمیگرده خط اول متن
print(text_file.read()) # اینجا دوباره متن را میخواند

# readline: خواندن فقط یک خط از متن
print(text_file.readline()) # Hello
print(text_file.readline()) # This is Python Course
print(text_file.readline()) # My name is MohamadMahdi

# readlines: خطوط یک متن را در قالب یک لیست جمع آوری می کند
textLines = text_file.readlines()
print(textLines) # ['Hello\n', 'This is Python Course\n', 'My name is MohamadMahdi']
# \n (new line) => یعنی خط جدید یا خط بعدی

# نکته مهم:
# اگر یک فایلی رو بوسیله اپ باز کردیم، در اصل ما یک کانکشنی بین نرم افزار و آن فایل ایجاد کرده ایم
# و این کانکشن باعث مصرف رم میشود و باید حتما وقتی کارمان با آن فایل تمام شد، آن کانکشن را ببندیم
# با دستور کلوز، میتوانیم آن کانکشن باز شده را ببندیم:
text_file.close()
# و وقتی که کانکشن رو بستیم، دیگه به آن فایل دسترسی نداریم:
print(text_file.read()) # ValueError: I/O operation on closed file.

# --------------------------------------------------------------------------------------------------
# with: با این دستور خیلی راحت تر میتوانیم با فایل کار کنیم و خیالمان از باز و بسته بودن کانکشن هم راحت می شود
with open(file_path) as File: # از فایل، یعنی به عنوان فایل درنظر بگیر، این فایل کلمه کلیدی نیست و می تواند هرچیزی باشد و فایل متنی ما الان داخل متغییر فایل هست
    print(File.read())
    File.seek(0)
    print(File.read())
# با این دستور، فقط به فایل داخل بدنه ویت دسترسی داریم، و خود کانکشن رو میبندد و دیگر نیاز نیست دستی خودمان کلوز رو فراخوانی کنیم
# و خارج از بدنه ویت، دیگر به آن فایل دسترسی نداریم، چون که کانکشن بسته شده است

# mode:w (write) => وقتی مد را روی دبلیو عوض کنیم، میتوانیم خودمان متن رو بنویسیم
with open(file_path, mode="w") as File:
    File.write('this is edited text')

# اگر دوباره آن را اجرا کنیم، آن متن قبلی رو اوراید می کند، و متن جدید اعمال میشود:
with open(file_path, mode="w") as File:
    File.write('this is edited text 2')

# mode:a (append) => در این مد، با هر بار اجرا، متن قبلی حفظ میشود، و متن جدید به آن اضافه می شود
with open(file_path, mode="w") as File:
    File.write('this is text from mode w\n') # \n => برای اینکه متن جدید در خط جدید نوشته شود

with open(file_path, mode="a") as File:
    File.write("this is new text from mode a")