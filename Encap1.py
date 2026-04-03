# Class creation 
class myClass:

    # private variable 
    __privateVar = 27 ;

    # private method 
    def __priMeth(self):
        print("I'm inside class myClass")

    #Function to print value of private variable 
    def hello(self):
        print("Priavte Variable value: ",myClass.__privateVar)

# Object vreation and method call 
foo = myClass()
foo.hello()
foo.__priMeth