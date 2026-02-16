# python program to read a file and handle errors

try:
    #open the file in read mode
    with open('sample.txt', 'r') as file:
        print("file content: \n")

         # read and print file line by line
        for line in file:
            print(line.rstrip())

except FileNotFoundError:
    print("error: the file 'sample.txt' does not exist")

except Exception as e:
    print("an unexpected error occurred:",e)
    


