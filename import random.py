import random
number=random.randint(1,50)
print(number)

color=["blue","green","yellow","orange","pink"]
randomitem=random.choice(color)
print(randomitem)
random.shuffle(color)
print(color)