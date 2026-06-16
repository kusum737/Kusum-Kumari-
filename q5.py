try:
    filename = input("Enter file name: ")

    file = open(filename, "r")
    data = file.read()

    if data == 0:
        print("File is empty!")
    else:
        print("Total lines:", len(data))

except FileNotFoundError:
    print("File does not exist!")

finally:
    print("Operation complete!")