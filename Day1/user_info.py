from object_class import User
from post import Post

app_user_one = User("Goodness", "edimehgoodness@gmail.com", "Goody.247", "Software Engineer")
app_user_one.get_user_info()

# app_user_one.change_job_title("Cloud Engineer")
# app_user_one.get_user_info()

app_user_two = User("Daniel", "edimehdaniel@gmail.com", "Danny.247", "Devops Engineer")
app_user_two.get_user_info()

post_one = Post (f"Hello, I am Goodness Edimeh, a Software Engineer", app_user_one.name)
post_one.get_post_info()
