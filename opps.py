class studentsname:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def greet(self):
        print(self.name,self.age)
s1=studentsname("akash",18)
s1.greet()
