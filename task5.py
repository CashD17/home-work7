#task 5:

products = ["milk", "cereal", "tomatoes", "pasta"]

print("The List of Products: ", products)
print(" 1. Add products")
print(" 2. Remove products")
print(" 3. The amount of products")

choice = int(input("Choose the option: "))


if choice == 1:
    the_product = input("Enter the product: ")

    products.append(the_product)
    print(products)
elif choice == 2:
    the_product = input("Enter the product: ")

    if the_product == "milk":
        products.remove("milk")
    elif the_product == "cereal":
        products.remove("cereal")
    elif the_product == "tomatoes":
        products.remove("tomatoes")
    elif the_product == "pasta":
        products.remove("pasta")    
    print(products)
elif choice == 3:
    print(len(products))    
else:
    print("invalid choice")       

