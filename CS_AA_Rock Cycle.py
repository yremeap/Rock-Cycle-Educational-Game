print("Capt. Alien: Congratulations [name] for completing your mission! You have finally found the three precious stones - Igneous, Sedimentary, and Metamorphic. Now, I'll teach you how it magical it is; it can transform to one another.")
print(" ")
print("First Stone: Igneous")

tries = 3

while tries>0:
    transform = input(" Which one would you like it to transform to? Type 1 for Sediments, 2 for Metamorphic, 3 for Magma: ")
    print(" ")
    
    if transform == "1":
        print("An Igneous rock transforms to Sediements if Weathering and Erosion occurs on it.")
        print(" ")
        
        while tries!=0:
            answer = input("Would you like to try the other options? Type 1 for Yes, 2 for No: ")
            print(" ")
            break
        
            if answer == "1":
                tries=tries-1
                print(" ")
                continue
            elif answer == "2":
                print("Great! Now, let's move onto the next stone.")
                tries = 0
                break
            else:
                print("Invalid input.")
                break
        
    elif transform == "2":
        print("An Igneous rock transforms to a Metamorphic rock if Heat and Pressure occurs on it.")
        print(" ")
        
        while tries!=0:
            answer = input("Would you like to try the other options? Type 1 for Yes, 2 for No: ")
            print(" ")
            break
            
            if answer == "1":
                tries=tries-1
                print(" ")
                continue
            elif answer == "2":
                print("Great! Now, let's move onto the next stone.")
                tries = 0
                break
            else:
                print("Invalid input.")
                break
        
    elif transform == "3":
        print("An Igneous rock transforms to Magma if it Melts.")
        print(" ")
        
        while tries!=0:
            answer = input("Would you like to try the other options? Type 1 for Yes, 2 for No: ")
            print(" ")
            break
        
            if answer == "1":
                print(" ")
                tries=tries-1
                continue
            elif answer == "2":
                print("Great! Now, let's move onto the next stone.")
                tries = 0
                break
            else:
                print("Invalid input.")
                break
        
    else:
        print("Invalid input.")
        break