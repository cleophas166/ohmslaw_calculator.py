
while True:  
    try:
        voltage = float(input("Enter voltage (V): "))
        resistance = float(input("Enter resistance (Ohms): "))

        if resistance == 0:
            print("Error: Resistance cannot be zero\n")
            continue  

        
        current = voltage / resistance
        power = voltage * current

        
        print(f"Current (I) = {current:.2f} A")
        print(f"Power (P) = {power:.2f} W\n")

    except ValueError:
        print("Invalid input! Please enter numbers only.\n")
        continue

    
    choice = input("Do you want to calculate again? (y/n): ")
    if choice.lower() != 'y':
        print("Program ended.")
        break
