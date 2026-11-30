####Write to an existing file
#To write into an existing file we must add a parameter to open() function.
#'a':for appening:will append at end of file
#'w':overwrite any existing content

print("\n-----Writing to existing file-------\n")
f=open("demofile.txt","a")
f.write("Now the file has More content")

f=open("demofile.txt")
print(f.read())

print("-----suig with statement------------")
with open("demofile.txt","a") as f:
    f.write("File has reached the limit!!!!")

with open("demofile.txt") as f2:
    print(f2.read()) 

###Overwrite the existing content:
print("\n-----------Overwrite the existing content--------------\n")
with open("demofile.txt", "w") as f:
  f.write("Woops! I have deleted the content!")

#open and read the file after the overwriting:
with open("demofile.txt") as f:
  print(f.read())     

####Create a new file
#to create a new file we can use open() function with parameter "x"
print("\n-----Create new file-------\n")
with open("demofile1.txt","x") as f:
   f.write("I have done some in mylife and I want to be great for me and myself.!!!!!")

with open("demofile1.txt") as f3:
   print(f3.read());      
       