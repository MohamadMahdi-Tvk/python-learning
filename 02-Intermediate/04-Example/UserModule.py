class User:
    def __init__(self, gotUserName="undefined", gotUserFamily="undefined", gotUserAge=0, gotUserEmail='', gotUserPass=''):
        self.userName = gotUserName
        self.userFamily = gotUserFamily
        self. userAge = gotUserAge
        self.userEmail = gotUserEmail
        self.userpass = gotUserPass
    
    def buyCourse(self):
        return f"{self.userName} can buy all courses"
        
    def readArticles(self):
        return f"{self.userName} can read all articles"
        
    def getUserBirthDate(self):
        return 2026 - self.userAge
        
        
# توضیحات: 
# در فانکشن اینیت، اومدیم خصوصیات یا اتربیوت های مربوط به کلاس را ایجاد کردیم
# و روشی که این کار را کردیم، خودش اتوماتیک یک اتربیوت میسازد و با مقداری که
# در متد سازنده دریافت کرده است، مقداردهی می کند؛ ولی میتوان این اتربیوت ها را خارج
# از اینیت هم قرار داد، ولی کاری که ما کردیم، راحت تر و سریع تر است
# از طرفی برای اتربیوت ها مقدار پیش فرض تعیین کردیم که اگر در نمونه سازی
# مقدار دهی نشدند، آن مقدار پیش فرض برای آنها مقداردهی شود
# و رفتار های بای کورس و رید آرتیکلز و گت یوزربرثدیت را برای کلاس پیاده سازی کردیم