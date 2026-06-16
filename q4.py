class InvalidAgeError(Exception):
    pass
class InvalidMarksError(Exception):
    pass

def stdent():
    try:
        name=int(input("enter name"))
        age=int(input("enter age: "))
        marks=int(input("enter a marks: "))
        
        if age<15 or age>30:
            print(InvalidAgeError)
        if marks<0 or marks>100:
            print(InvalidMarksError)
            
        print("Student registered successfully")
    except
            
            

















        