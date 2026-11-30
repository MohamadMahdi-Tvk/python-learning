from UserModule import User

mohamamd = User('mohammad', "tavakoli", 30, "mohamadmahdi@gmail.com", "123456")
alireza = User('alireza', "karimi", 6, "alireza@gmail.com", "654321")
hamid = User()

print(f"{mohamamd.userName} {mohamamd.userFamily} {mohamamd.userAge}")
print(f"{alireza.userName} {alireza.userFamily} {alireza.userAge}")
print(f"{hamid.userName} {hamid.userFamily} {hamid.userAge}")

# استفاده از رفتاری که برای کلاس پیاده سازی کرده ایم برای نمونه ها، به اسم بای کورس:
print(mohamamd.buyCourse())  # mohammad can buy all courses
print(alireza.buyCourse())  # alireza can buy all courses
print(hamid.buyCourse())  # undefined can buy all courses

# استفاده از رفتار ریدآرتیکلز برای نمونه ایجاد شده از کلاس:
print(mohamamd.readArticles())  # mohammad can read all articles

# استفاده از رفتار گت یوزربرثدیت برای نمونه ایجاد شده از کلاس:
print(mohamamd.getUserBirthDate())  # 1996

