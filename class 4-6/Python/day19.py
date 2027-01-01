class AgeError(Exception):
    pass
age = int(input("Enter an age: "))
try:
    if 0 <= age <= 60:
        print("valid age")
    else:
        raise AgeError("invalid age")
except AgeError as age:
    print(age)
print("Thank you")