def main():
    x = int(input("Enter a number: "))
    print("The square of", x, "is", square(x))

def square(num):
    return num * num


main()