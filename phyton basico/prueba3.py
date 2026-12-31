print("--- del dict list ---")

list_of_keys = ['access_level' , 'age']

employee = {
    'name': 'steven santiago',
    'email':'email' 'example@example.com',
    'access_level': 5,
    'age': 29
}

for key in list_of_keys:
    employee.pop(key)

print(employee)