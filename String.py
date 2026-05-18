class IOSString:
    def __init__(self):
        self.value = ""

    def get_String(self):
        self.st1 = input("Enter the string: ")

    def print_String(self):
        print("Result is: ", self.st1.upper())

str1 = IOSString()

str1.get_String()
str1.print_String()