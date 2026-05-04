#exercise 1


# define a function get_interval()
def get_interval():

# Asks the user to input two integers a and b via the command line
    a = int(input("Please enter a: "))
    b = int(input("Please enter b: "))
#Returns a list of numbers from a to b (including a and b)
    numbers = list(range(a, b + 1))
    return numbers




#exercise 2
def count_a(str):
    count = 0
    for letter in str:
        if letter.lower == "a":
            count = count + 1
    return count


#exercise 3
count = 0
while True: 
    word = input("Please enter a word")
    count = count + 1
    if word.lower() == "end":
        break
print("You entered", count, "words")


#exercise 4: 
def greet_user(age):
    if age >= 18:
        return("Hello Sir/Madam")
    elif age  < 18 and age >= 6:
        return("Hello lil one!")
    else:
        return("Hey! You're too young to write!")


#exercise 5
def read_ten():
    numbers = []
    for i in range(10):
        while True:
            try:
                num = float(input("Please enter a number: "))
                numbers.append(num)
                break
            except:
                print("Please enter only float numbers: ")
    return numbers