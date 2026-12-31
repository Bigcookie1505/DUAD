print("--scope training--")



def local_scope():
    age = 25
    print("local scope:" , age)



local_scope()
# print (age)  # This will raise an error because age is not defined in the global scope


score = 100  # Global variable

def global_scope():
    global score  # Declare that we are using the global variable
    print("global scope:", score)
    score = 200

global_scope()
print("new score:", score)