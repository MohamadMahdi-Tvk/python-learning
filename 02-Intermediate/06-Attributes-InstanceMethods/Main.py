class User:
    def __init__(self, gotName, gotFamily, gotAge):
        self.name = gotName
        self.family = gotFamily
        self.age = gotAge
        
    def showFullName(self):
        return f"{self.name} {self.family}"
    
    def userAgeStatus(self):
        return "adult" if self.age > 18 else "not adult"

me = User('mohamadmahdi', 'tavakoli', 30)
you = User('alireza', 'karimi', 6)

print(me.showFullName())
print(me.userAgeStatus())

print(you.showFullName())
print(you.userAgeStatus())

