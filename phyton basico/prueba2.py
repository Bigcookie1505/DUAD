print("---dictionary of two lists---")

list_1 = ['first_name' , 'last_name', 'role']
list_2 = ['steven', 'santiago', 'tech appliance']


dictionary = {}

for i in range(len(list_1)):
     key = list_1[i]
     value = list_2[i]
     dictionary[key] = value

print(dictionary)