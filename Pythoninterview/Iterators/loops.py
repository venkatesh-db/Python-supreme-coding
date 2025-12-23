
class iterators:

    def __init__(self,m):
        #  it can  have only variable 
        self.max=m
        self.current=1

    def __iter__(self):
        print("iter")
        return self 

    def __next__(self):
       #  retun current value in  variable value 

       if self.current > self.max:
           raise StopIteration
       print("next")
       value=self.current
       self.current +=1
       return value
    

bond=iterators(3)
print("before loop")
for i in bond: # firt call __iter__ , __next__
     print(i)
print("end of loop")
