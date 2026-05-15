# task 4:

mixed = ["twin", 41, 6.7, True]

print("The List: ", mixed)

element = input("enter an element of your choice: ")

if element == "twin":
    mixed.remove("twin")
elif element == "41":
    mixed.remove(41)
elif element == "6.7":
    mixed.remove(41)
elif element == "True":
    mixed.remove(True)
else:
    print("invalid choice")

print(mixed)        

        
