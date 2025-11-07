try:
    with open("sample.txt", "r") as f1:
        lines = f1.readlines()

    print("Reading the file content:")   
    for i in range(0, len(lines)):
        print(f"Line {i+1}: {lines[i].strip()}")
except FileNotFoundError:
    print("Error: The file 'sample.txt' does not exist.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")