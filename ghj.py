# 1. Create a text file named student.txt and write your name, city, and mobile number into it.
# Create a text file and write details into it
# f = open("create.txt", "x")
# file = open("l.txt", "x")


# file = open("demo.txt", "w")

# print(file.write("Name: Dhruv Panchal\n"))
# print(file.write("City: Ahmedabad\n"))
# print(file.write("Mobile Number: 9876543210\n"))

# file.close()

# 2.Read and display all content from a file named info.txt.
# Read and display all content from info.txt

# file = open("loop.txt", "r")

# content = file.read()

# print(content)

# file.close()

# 3. Count the total number of characters in a file.
# file = open("student.txt","r")
# data = file.read()     

# count = len(data)      

# print("Total characters :", count)

# file.close()

# 4. Count total words present in a text file.
# file = open("loop.txt","r")
# data = file.read()
# words = data.split()

# total = len(words)

# print("Total words:", total)

# file.close()
# 5. Count total lines in a file.
# count = 0

# file = open("loop.txt", "r")

# for line in file:
#     count = count + 1

# print("Total lines :", count)

# file.close()

# 6. Append new data "Python File Handling" into an existing file.
# file = open("loop.txt")
# file.write("Python File Handling")

# file.close()

# print("Data appended successfully")
# 7. Copy content from file1.txt to file2.txt.
# f1 = open("loop.txt", "r")

# data = f1.read()

# f2 = open("demo.txt", "w")

# f2.write(data)

# print("Content copied successfully")

# f1.close()
# f2.close()
# 8. Read the first 5 lines from a file.
# file = open("loop.txt","r")

# 9. Read a file line by line using a loop.
# file = open("loop.txt","r")
# for line in file:
#     print(line)
# file.close()
# 10. Find how many times the word "Python" appears in a file.
# file = open("loop.txt","r")
# data = file.read()
# count = data.count("python")
# time = data.time("python")
# print("python words appears:",count,"time")
# file.close()
# 11. Create a fille and store 5 student names, then display them one by one.
# file = open("student.txt","r")

# f = open("student.txt", "w")

# for i in range(5):
#     name = input("Enter student name: ")
#     f.write(name + "\n")
# f.close()


# f = open("student.txt", "r")

# print("student Names:")

# for line in f:
#     print(line)

# f.close()
# 12. Remove all blank lines from a text file.
# with open("print.txt", "r") as f:
#     lines = f.readlines()

# with open("print.txt", "w") as f:
#     for line in lines:
#         if line.strip():
#             f.write(line)
# 13. Convert all file content into uppercase and store it in another file.
loop_file = "loop.txt"
demo_file = "demo.txt"
# with open(loop_file, "r") as f:
#     content = f.read()

# with open(demo_file, "w") as f:
#     f.write(content.upper())

# print("Uppercase content written to", loop_file)
# 14. Check whether a file exists or not using Python.
# file = open("demo.txt","r")
# from pathlib import Path
# file_Path = Path("hj.txt")
# if file_Path.is_file():
#     print("file is exists")
# else:
#     print("file do not exists")
# 15. Create a program that merges content of two files into a third file.
# file1_name = "loop.txt"
# file2_name = "demo.txt"
# merged_file_name = "file2.txt"
# merged_file_name = "create.txt"
# merged_file_name = "student.txt"

# with open(loop_file, "r") as file1:
#     content1 = file1.read()

# with open(demo_file, "r") as file2:
#     content2 = file2.read()

# with open(merged_file_name, "w") as merged_file:
#     merged_file.write(content1)
#     merged_file.write("\n")
#     merged_file.write(content2)

# print("Contents merged successfully into", merged_file_name)

