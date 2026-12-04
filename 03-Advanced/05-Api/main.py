# Api

# برای اینکه بتوانیم از داخل پایتون، به یک ای پی آی، رکوئستی را ارسال کنیم باید پکیج رکوئست رو نصب کنیم
# اگر در محیط ویرچوال اینوایرنمنت باشیم، کافیست از پیپ اینیستال استفاده کنیم:
# pip install requests

# سپس آن را ایمپورت می کنیم:
import requests

# requests. => اگر این رو تایپ کنیم، میتونیم لیستی از تمامی متد ها برای ای پی آی رو مشاهده کنیم

# get:
# به این متد یک آدرس میدهیم تا آن را برگرداند و ریسپانس برگشتی رو داخل یک متغییر نگهداری می کنیم:
response = requests.get("https://jsonplaceholder.typicode.com/users")
print(response) # <Response [200]>
# در خروجی یک آبجکت از نوع ریسپانس بر میگرداند با استاتوس کد 200 برمیگرداند، یعنی ریسپانس ما با موفقیت بازگشت داده شده است

# اما این ریسپانس یکسری دستورات دیگری هم دارد مثل تکست، که کل دیتا رو برمیگرداند:
# print(response.text)

# با استفاده از ایندکس به خود آیتم ها هم میتوانیم دسترسی داشته باشیم:
# اما باید دیتا به فرمت جیسان تبدیل شود:
jsonData = response.json()
print(jsonData[0]) # اولین آیتم رو بر میگرداند

# ایتریت کردن روی تمامی آیتم ها:
for user in jsonData:
    print(user)

# اگر فقط اسم کاربران را نیاز داشتیم:
for user in jsonData:
    print(user['name'])

# و هر دیتای دیگری خواستیم میتوانیم واکشی کنیم:
for user in jsonData:
    print(f"{user['id']} - {user['name']}")


# واکشی اطلاعات بوسیله کوئری پارامیترز، یعنی میتوان فیلتر کرد
# به این صورت میشود تعریف کرد:
# res = requests.get("https://jsonplaceholder.typicode.com/comments?postId=1")
# به این روش هم می شود:
res = requests.get("https://jsonplaceholder.typicode.com/comments", params={'postId': 1})
for data in res.json():
    print(data)


# post: برای ارسال دیتا به سمت سرور
# res = requests.post("https://jsonplaceholder.typicode.com/posts")
# print(res) # <Response [201]>
# print(res.json()) # {'id': 101}