text = "Hello World"

def count_letters(text):
    uppercase = 0 
    lowercase = 0


    for letter in text:
        if letter.isupper():
            uppercase += 1
        elif letter.islower():
            lowercase += 1


    print("uppercase letters:", uppercase)
    print("lowercase letters:", lowercase)

count_letters(text)