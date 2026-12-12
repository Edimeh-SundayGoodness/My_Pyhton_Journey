while True:
    try:
        num1 = float(input("Enter the first number\n"))
        num2 = float(input("Enter the second number\n"))    
    except ValueError:
        print("Please enter a valid number")
        result = "No calculation"

    else:
        operation = input("Enter desired operation\n")

        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/":
            if num2 == 0:
                result = "No result"
                print("Cannot divide by zero")
            else:
                result = num1 / num2       
        else:
            result = "No result"
            print("Not a valid operation")

        print(f"{num1} {operation} {num2} = {result}")


    
        
        