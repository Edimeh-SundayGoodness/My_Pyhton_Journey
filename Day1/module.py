def days_to_units(num_of_days, unit):
    if unit == "hours":
        return f"{num_of_days} days are {num_of_days * 24} {unit}"
    elif unit == "minutes":
        return f"{num_of_days} days are {num_of_days * 24 * 60} {unit}"
    elif unit == "seconds":
        return f"{num_of_days} days are {num_of_days * 24 * 60 * 60} {unit}" 
    else:
        return "Invalid unit. Please enter 'hours', 'minutes', or 'seconds'."

def validate_input(days_and_units_dictionary):
    try:
        user_input_number = int(days_and_units_dictionary["days"])
        if user_input_number > 0:
            calculated_value = days_to_units(user_input_number, days_and_units_dictionary["unit"])
            print(calculated_value)
        elif user_input_number == 0:
            print("You entered 0 days, which is equal to 0 hours.")
        else:
            print("You have entered a negative number")
    except ValueError:
        print("Please enter a valid number of days.")

user_input_message = "Hey user, enter number of days and conversion unit \n"