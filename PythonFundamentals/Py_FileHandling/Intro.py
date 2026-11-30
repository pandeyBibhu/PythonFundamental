#File Handling is an important part web application.
#It has several function for creating,updating and Deleting the files.


##File Open function():
#Open():We use Open function to open the files.
#While opening the files we have pass few parameters like:fileName,mode
#We have different methods and MOde:
#1:"r":read-> open the file for reading and throws error if not exists
#:2:"a":append->Open the file for appending and Creating the file if file doesnt exist
#3:"w":write->Opening the file to write,Create the file if doesnt exist.
#4:"x":create->Creates the specified file,return an error if the file doesnt exist

###In some cases additionaly we can specify ,if the file should be handled as binary or text mode.
#"t"-Text-Default,Text mode
#"b"-binary-Binary mode(images)
#Syntax:
f =open("demofile,txt")#to open the file and reading its enough
f=open("demofile.txt","rt")