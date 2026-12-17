'''
name: Mateo Sandoval-Luna
email: mateo.sandoval@und.edu

Project 7 part 1
created using AI assistance
'''
file_name = input("Enter a file name: ")
out_file = open(file_name, "w")

# Ask for the first class name
class_name = input("Enter a class name (or press Enter to quit): ")

# Keep going until the user enters an empty string
while class_name != "":
    grade = input("Enter the anticipated grade: ")
    credits = int(input("Enter the number of credits: "))

    # Write the class info on one line, separated by colons
    out_file.write(class_name + ":" + grade + ":" + str(credits) + "\n")

    class_name = input("Enter a class name (or press Enter to quit): ")