class Computer:
    def __init__(self):
        self.name="Anitha"
        self.age=24
    def compare(self,other):
        if self.age==other.age:
            return True
        else:
            return False 
c1=Computer()
c2=Computer()
print(c1.name)
c1.age=28
print(c2.name)
print(c1.age)
print(c2.age)
if c1.compare(c2):
    print("They are same")
else:
    print("They are different")


#print(id(c1))
#print(id(c2))