from datetime import datetime

user_input = input("Enter your goal with a deadline separated by a colon \n")
user_input_list = user_input.split(":")  

goal = user_input_list[0]
deadline = user_input_list[1]

deadline_date = datetime.strptime(deadline, "%d.%m.%Y")
today =  datetime.today()

# calculate how many days are left until the deadline

calculated_deadline = deadline_date - today
app_reply = f"Dear User!!, your goal is to {goal} and you have {calculated_deadline.days} days left until the deadline. Good luck!!!"

print(app_reply)