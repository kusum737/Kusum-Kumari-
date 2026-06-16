class person:
    def walk(self):
        print("person is walking ")
    def talk(self):
        print("talking")
class Teacher(person):
    def teach(self):
        print("teacher is teaching")
class student(person):
    def study(self):
        print("student styding now")
    
    
t=Teacher()
t.walk()
t.talk()
t.teach()

s=student()
s.walk()
s.talk()
s.study()

