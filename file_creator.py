name = input("What's your name? \n")
color = input("What's your favorit color? \n")

with open('example.txt', 'w') as file:
    file.write(f"{name} created this file")
    file.write(f"{name} likes the color{color}")

