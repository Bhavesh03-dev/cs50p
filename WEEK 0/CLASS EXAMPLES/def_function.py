# 'def' is a keyword in Python that is used to define a function, which is a block of reusable code that performs a specific task.

# IMPORTANT : A function has to be defined before it is called in the code. If you try to call a function before it is defined, Python will raise a NameError.



def greet_user(to):
    first_name, last_name = to.split(" ")
    print("Hello, " + to + "!") 
    print(f"{first_name} Welcome to the program.")
    print(f"I came to know that you belong from {last_name} family.")

name = input("What is your full name? ").strip().title()
greet_user(name) 

# In the above code, we defined a function called greet_user that takes one parameter, to. Inside the function, we split the full name into first name and last name using the split() method. Then we print a personalized greeting using concatenation and formatted strings.