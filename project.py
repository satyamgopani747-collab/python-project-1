print("Namste! user nice to meet you!")
print("welcome for information on health maintenance")
print("please fill the form")

name = input("Plese enter your name = ")
age = int(input("Plese enter your age = "))
height =float(input("Plese enter your height = "))
weight = float(input("Plese enter your current weight = "))
loose = float(input(" How many kg do you want to loose ? = "))

print(" Thank you for sharing the information with us .")

print(f"{name} and data type is {type(name)}")
print(f"{age} and data type is {type(age)}")
print(f"{height} and data type is {type(height)}")
print(f"{weight} and data type is {type(weight)}")
print(f"{loose} and data type is {type(loose)}")

if (loose > 5):
    print("you need start cutting")
else :
    print("you need to start bulking")
    
print("Thanks for visiting")