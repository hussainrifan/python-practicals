# def problem1(values):
#     count=[]
#     for i in values:
#        count.append(i*2)
      
#     return count.pop()

# print(problem1([1,2,3,4]))

# class car:
#     def __init__(self,name,rate):
#         self.name=name
#         self.rate=rate

#     def running(self):
#         print("running")
# car1=car("bmw",1000000)
# car2=car("benz",200000)

# print(car1.name,car1.rate)
# car1.running()


class animal:
  def first(self):
    print("animal")
    
dog=animal()
dog.first()


class animal2(animal):
   def second(self):
      print("animal2")

cat=animal2()
cat.second()
cat.first()     

