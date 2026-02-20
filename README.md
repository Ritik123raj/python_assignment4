# python_assignment4
📌 Task (d) 1 — task(d)1.py
Title: Read a File and Handle Errors

Objective

This program:

Opens and reads a text file named sample.txt.

Prints its content line by line with line numbers.

Handles the error gracefully if the file does not exist.

Concepts Used

open() function

File modes ("r")

with statement (context manager)

enumerate() for line numbering

Exception handling (FileNotFoundError)

try-except block

How It Works

The program attempts to open sample.txt in read mode.

If the file exists:

It prints each line with its corresponding line number.

If the file does not exist:

It catches the FileNotFoundError

Displays a proper error message instead of crashing.

Sample Output

If file exists:

Reading file content:
Line 1: This is a sample text file.
Line 2: It contains multiple lines.

If file does not exist:

Error: The file 'sample.txt' was not found.
📌 Task (d) 2 — task(d)2.py
Title: Write and Append Data to a File
Objective

This program:

Takes user input and writes it to a file named output.txt.

Appends additional user input to the same file.

Reads and displays the final content of the file.

Concepts Used

File modes:

"w" → Write mode

"a" → Append mode

"r" → Read mode

input() function

File handling using with statement

How It Works

The program asks the user to enter text.

It writes the input into output.txt.

It then asks for additional text.

The second input is appended to the same file.

Finally, the program reads and displays the complete file content.

Sample Execution
Enter text to write to the file: Hello, Python!
Data successfully written to output.txt.

Enter additional text to append: Learning file handling in Python.
Data successfully appended.

Final content of output.txt:
Hello, Python!
Learning file handling in Python.
▶️ How to Run the Programs

Make sure Python is installed on your system.

Run the files using:

python task(d)1.py
python task(d)2.py
📚 Learning Outcomes

After completing these tasks, you will understand:

Basic file operations in Python

Difference between write and append modes

How to read file contents

How to handle file-related exceptions properly

Best practice of using with statement for file handling

✅ Conclusion

These two programs demonstrate fundamental file handling techniques in Python. Mastering these concepts is essential for working with data storage, logs, configuration files, and real-world applications.
