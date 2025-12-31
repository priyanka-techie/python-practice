import matplotlib.pyplot as plt
skills = ["Python" ,"SQL", "PowerBI"]
rating = [9,8,7]
plt.barh(skills,rating)
plt.title("Skill Rating")
plt.show()