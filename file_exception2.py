# take user input and write it to output.txt
data = input("enter a number")

with open("output.txt","w") as file:
    file.write("user entered:" + data + "\n")

# append additional data to the same file
with open("output.txt","a") as file:
    file.write("this is appended data. \n")

# read and display the final content of the file
with open("output.txt","r") as file:
    content = file.read()
    print("\nfinal content of the file:",)
    print(content)