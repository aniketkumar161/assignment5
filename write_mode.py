# Open file in write mode
with open("names.txt", "w") as file:

    # Take 5 names from user
    for i in range(5):
        name = input("Enter a name: ")
        file.write(name + "\n")

# Open same file in read mode
with open("names.txt", "r") as file:

    print("\nNames in file:")
    print(file.read())