try:
    # Try to open file
    with open("data.txt", "r") as file:
        print(file.read())

# Catch exception if file does not exist
except FileNotFoundError:
    print("File not found!")