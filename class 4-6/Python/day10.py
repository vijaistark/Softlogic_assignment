def check1():
    n = int(input("Enter a number: "))
    if n % 2 == 0:
        print("Even")
    else:
        print("Odd")
        
def check2(n):
    if n % 2 == 0:
        print("Even")
    else:
        print("Odd")

def check3():
    n = int(input("Enter a number: "))
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"

def check4(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"


check1()

n = int(input("Enter a number: "))
check2(n)

print(check3())

n = int(input("Enter a number: "))
print(check4(n))