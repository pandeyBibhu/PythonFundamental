#open():
f=open("demofile.txt")
print(f.read())

###File is located into another location:
#We have specify the file path
print("\n------Reading from filePath and file located in different location--------\n") 
f=open("F:\\PlaywrightWithPython\\PythonFundamentals\\demofile2.txt")
print(f.read())

####With Statement
#Using with statement also we can open files and We dont need be worried about closing the  files.
print("\n-------With Statement----------\n")
with open("demofile.txt") as f:
    print(f.read());

###CLOSE flies:
#The best practice while working ith files to close the afer it has been used.
#If you are not using with statement then alsways close the files.
print("-----closing the file------------")
f=open("demofile.txt")
print(f.readline())
f.close();

##Read only part of files
#By default read function return whole text from the file.
#When you want specific number of character to be returned then we must use parameter inside read function.
print("\n------Reading specific number of character from file-------\n")
with open("demofile.txt") as f:
    print(f.read(100))

##READLINE():    
#you can return only one line by using readline() function
print("\n-----Using readLines---------\n")
with open("demofile.txt") as f:
    print(f.readline());
    print(f.readline());

print("\n----using loops for readline()------\n")
with open("demofile.txt") as f:
    for x in f:
        print(x)

