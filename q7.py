students={"Kusum","neha","veda","neha","bidish","bidish"}
print(students)
students.add("gayatri")
students.add("Khusbhu")
print(students)
student={
    "bidish":67
    "gayatri": 78
    "neha":89
    "Kusum": 94
    
}
for name, marks in students:
    if marks>=75:
        print("distinct") 
    elif marks>=60:
        print("pass")
    else:
        print("fail")








