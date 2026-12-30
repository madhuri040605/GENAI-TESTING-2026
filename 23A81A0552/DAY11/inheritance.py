class parent:
    def house(self):
        print("this is parent class")
class child1(parent):
    def car(self):
            print("this is child class")
obj=child1()
obj.house()
obj.car()