class student:
    def getstudent(self):
        self.name = "Vijay"
        self.rollno = 123119
        self.mark1= 96
        self.mark2 = 99
        self.mark3 = 78
        

    def showstudent(self):
        print("your name is ",self.name,"\nyour roll no is ",self.rollno)

class addition(student):
    def addition(self):
        self.c = self.mark1+self.mark2+self.mark3
        print("your mark1 is ",self.mark1,"\nyour mark2 is ",self.mark2,"\nyour mark3 is ",self.mark3 ,"\nAddition",self.c)

class average(addition):
    def avg(self):
        self.d = self.c /2
        print("average is ",self.d)


s1 = average()

s1.getstudent()
s1.showstudent()
s1.addition()
s1.avg()
