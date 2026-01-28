class square:
    def __init__(self,side):
        self.side=side
    def area(self):
        print(f"The area of square is {self.side*self.side}")

class circle:
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        print(f"The area of square is {3.14*self.radius*self.radius}")
class rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        print(f"The area of rectangle is {self.length*self.breadth}")
obj=square(10)
obj1=rectangle(10,20)
obj2=circle(10)
for shape in (obj,obj1,obj2):
    shape.area()
        