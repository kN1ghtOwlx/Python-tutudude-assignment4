try:
    data = input("Enter text to write to the file: ")
    with open("output.txt", "w") as f1:
        f1.write(data + "\n")

    add_data = input("Enter some additional data to add: ")
    with open("output.txt", "a") as f1:
        f1.write(add_data + "\n")

    print("Final content of output.txt:")
    with open("output.txt", "r") as f1:
        for lines in f1:
            print(lines.strip())

except Exception as err:
    print(f"An unexpected error occurred: {err}")
