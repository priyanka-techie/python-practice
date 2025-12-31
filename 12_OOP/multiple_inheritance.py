class Father:
    def skills(self):
        print("Father: Gardening")

class Mother:
    def skills(self):
        print("Mother: Cooking")

class Child(Father, Mother):
    def all_skills(self):
        Father.skills(self)
        Mother.skills(self)

c = Child()
c.all_skills()
