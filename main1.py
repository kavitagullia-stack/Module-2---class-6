#create  class computer with max price as private property . create a meathod sell to display tha selling price and  a meathod set max price to change the  private attribute max price .
#now create a obj coputer and try changing the max price and use the sell funcyion to upadte the selling price.


class computer:
    def __init__(self):
        self.__maxprice=900
    def sell(self):
        print(f"Selling price is {self.__maxprice} ")
    def setmaxprice(self,price):
        self.__maxprice=price
c=computer()
c.sell()
c.__maxprice=1000
c.sell()
c.setmaxprice(2000)
c.sell()


