# Open file in append mode
with open("log.txt", "a") as file:
    file.write("Program run successfully\n")

# Read and print all logs
with open("log.txt", "r") as file:
    print("All Logs:\n")
    print(file.read())