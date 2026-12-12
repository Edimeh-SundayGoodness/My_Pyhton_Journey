# import module
# from module import * ----- used to import all the functons from the module.py file
# import module as mod ----- used to import all the functions from the module.py file and give it an alias name
from module import validate_input, user_input_message
# import os

# print("Hello world")

# print(os.name)
def greet(name, age):
    print(f"My name is {name}, I am {age} years old")
    print("Nice to meet you!")

# greet("Aliana", 19)

# calculation_to_unit = 24
# name_of_unit = "hours"

# def days_to_units(num_of_days):
#     return f"{num_of_days} days are {num_of_days * calculation_to_unit} {name_of_unit}"

# user_input = input("Enter number of days and I will convert it to hours! \n")
# print(days_to_units(int(user_input)))

                                            # IF/ELSE STATEMENT

user_input = ""
while user_input != "exit":
    user_input = input(user_input_message)
    days_and_unit = user_input.split(":")
    print(days_and_unit)


    #DICTIONARY DATA TYPE EXMAPLE 
    days_and_units_dictionary = {"days": days_and_unit[0], "unit": days_and_unit[1]}
    print(days_and_units_dictionary)
    validate_input(days_and_units_dictionary)

    # module.validate_input()
    # print(list_of_days)
    # print(set(list_of_days))

    # print(type(list_of_days))
    # print(type(set(list_of_days)))
    # for num_of_days_element in set(list_of_days):
    

# .split() function is used a return a list of a string data type

                                    # LIST EXAMPLES

my_list = ["Favour", "Goody", "Danny"]         
my_list.append("Mummy") 
# print(my_list[3])        

                                   # SET EXAMPLES
# my_set = {"Favour", "Goody", "Danny"}
# for names in my_set:
#     print(names)

# my_set.add("Daddy")
# print(my_set)

# my_set.remove("Goody")
# print(my_set)