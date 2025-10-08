filename = input("Enter the filename to read: ")

try:
    with open(filename, 'r') as file:
        content = file.read()
        modified = content.upper()

    with open('modified_output.txt', 'w') as new_file:
        new_file.write(modified)
    print("Modified content written to 'modified_output.txt'.")

except FileNotFoundError:
    print("Error: The file does not exist.")
except IOError:
    print("Error: The file could not be read.")