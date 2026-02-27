class Car:
  def _init_(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Drive!")

class Boat:
  def _init_(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Sail!")

class Plane:
  def _init_(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Fly!")

Car1 = car("Ford", "Mustang")       #Create a Car class
boat1 = boat("ibiza", "Touring 20") #Create a Boat class
plane1 = Plane("Boeing", "747")     #Create a Plane class

for x in (car1, boat1, plane1):
    x.move()