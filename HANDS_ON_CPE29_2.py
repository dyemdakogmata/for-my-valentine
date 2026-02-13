km_input = input("Enter distance in kilometers: ")
if km_input.isdigit():
    km = int(km_input)
    
    if km > 0:
        miles = km / 0.6214
        print(km, "kilometers is equal to", miles, "miles")
    else:
        print("Please enter a positive number.")
else:
    print("Invalid input. Please enter numbers only.")