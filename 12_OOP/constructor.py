class Car:
  def __init__(self,brand, model):
      self.brand = brand
      self.model = model
      print("Car object created!")
c1 = Car("Toyota","Innova")
c2 = Car("Hyundai", "i20")

print(c1.brand,c1.model)
print(c2.brand, c2.model)
    