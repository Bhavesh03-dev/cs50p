# This program says hello.
print("hello, world")

# This program asks for the user's name and greets them.
name = input("What is your name?    ")
print("Hello, " + name + "!")


 #  Concatenation is the process of joining two strings together. In this case, we are joining "Hello, " with the user's name and an exclamation mark to create a personalized greeting.
 # Also concatenation can be done using the '+' operator, which combines two strings into one literally without adding any spaces or formatting. For example, "Hello, " + name + "!" will produce a single string that includes the user's name in the greeting.
 # But concatenation with , the comma operator, will add a space between the strings. For example, print("Hello,", name, "!") will produce "Hello, [name] !" with a space after the comma and before the exclamation mark.

 # The print fuction automatically adds a newline character at the end of the output, so each print statement will appear on a new line in the console.

# ORIGINAL DOCUMENTATION OF PRINT FUCTION: print(*objects, sep=' ', end='\n', file=sys.stdout, flush=False)

 # BUT, if you want to print multiple items on the same line, you can use the end parameter of the print function. For example, print("Hello,", name, end=" ") will print "Hello, [name] " without moving to a new line afterward.
print("Hello, ",  end=" ")
print(name)

#Naturally this program should have printed "Hello, " and name in different line but as we modified the print function, the first print function did not move the cursor to the next line.

#Also, you can use the sep parameter of the print function to specify a different separator between multiple items. For example, print("Hello,", name, sep="-") will produce "Hello,-[name]" with a hyphen instead of a space between the greeting and the name.
print("Hello,", name, sep="-")

#Escape Characters

print("Hello, \n" + name + "!") # \n is an escape character that represents a newline. This will print "Hello," on one line and the user's name on the next line.
print("Hello, \t" + name + "!") # \t is an escape character that represents a tab. This will print "Hello," followed by a tab space and then the user's name.
print("Hello, \"My friend\"") # \" is an escape character that allows you to include double quotes inside a string. This will print 'Hello, "My friend"' with the quotes around My friend.


# The 'f' feature in Python allows you to create formatted strings, which can include variables and expressions directly within the string without needing to use concatenation or the '+' operator.
print(f"Hello, {name}!")
