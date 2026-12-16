def display(*elements):
    print(elements)
display(10,20)

print("----------")

result = lambda a:a*10
print(result(199))

print("----------")

def d1(**ele):
    print(ele)

d1(rollno=1, name="arjun")

print("----------")

def  display(rollno, name, mark):
    print('ROLLNO ', rollno, ' NAME ', name, ' MARK ', mark )

display(name = 'arjun', mark=78, rollno = 1)

print("----------")


def fact(n):
    if n == 1:
        return 1
    else:
        r = n* fact(n-1)
    return r

print(fact(5))

