try:
    # Attempt to open the file
    with open("sample.txt", "r") as file:
        print("Reading file content:")

        # Read and print line by line
        for line_number, line in enumerate(file, start=1):
            print(f"Line {line_number}: {line.strip()}")

except FileNotFoundError:
    # Handle case where file does not exist
    print("Error: The file 'sample.txt' was not found.")