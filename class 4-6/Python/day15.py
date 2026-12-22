class student():
    def getstudent(self):
        self.name = input("enter a name: ")
        self.id =   int(input("Enter your roll id : "))
        self.sub1 = int(input("Enter your mark1 : "))
        self.sub2 = int(input("Enter your mark2 : "))
        self.sub3 = int(input("Enter your mark3 : "))
        self.sub4 = int(input("Enter your mark4 : "))
        self.sub5 = int(input("Enter your mark5 : "))

    def displaystudent(self):
        print("your name is ",self.name,"\nyour roll number is ",self.id)
        print("Your total mark is : ",(self.sub1+self.sub2+self.sub3+self.sub4+self.sub5))
        print("Your Average mark is : ",((self.sub1+self.sub2+self.sub3+self.sub4+self.sub5)/5))
stu = student()
stu.getstudent()
stu.displaystudent()