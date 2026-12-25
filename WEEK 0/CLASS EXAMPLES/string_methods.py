# Ask user for their name
name = input("What is your name? ")

# Remove whitespaaces(from the left and right) from the name using the strip() method
name = name.strip()


# Capitalize the name - only capitalizes the first letter of the the name and makes the rest of the letters lowercase, but only capitalized the first letter of the first word in the string. For example, if the user enters "john doe", it will become "John doe".
name = name.capitalize()




# Greet the user using concatenation
print("Hello, " + name + "!")



# To do everything in one go we can :-

name1 = input("What is your full name? ").strip().title() #Here the title () method capitalizes the first letter of each word in the string.

# "SPLIT" method can be used to separate a string into a list of strings based on a specified delimiter. By default, it splits the string at whitespace characters (spaces, tabs, newlines).

first_name, last_name = name1.split(" ") # Here we are splitting the full name into first name and last name based on the space character.
print(f"Hello, {first_name}!")
print(f"Your last name is {last_name}.")