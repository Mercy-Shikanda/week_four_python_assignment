# Error Handling Lab

filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as file:
        content = file.read()
        print("\nFile content:\n")
        print(content)
except FileNotFoundError:
    print("Error: The file does not exist ❌")
finally:
    print("Yeeey. I have lernt how to handle files in Python!")
    file.close()
