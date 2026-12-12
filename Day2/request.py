import requests

response = requests.get("https://gitlab.com/api/v4/users/nanuchi/projects")
# print(response.json())
# print(type(response.json()))
# print(response.json()[0])

my_project = response.json()

for project in my_project:
    print(f"Project Name: {project["name"]}\n Project Url:{project["web_url"]}\n")
