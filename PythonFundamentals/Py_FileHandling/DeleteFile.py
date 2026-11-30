####To remove any file we must import OS module.
#And RUn its os.remove() function
###check if file exist
import os
if os.path.exists("demofile1.txt"):
 os.remove("demofile1.txt");
else:
 print("File does not exist!!!!");

###delte folder:
#To delete the folder we can use rmdir(folder name)

# import os
if os.path.exists("Mydir"):
 os.rmdir("Mydir")
 print("Folder deleted successfully!!!!!!")
else:
 print("Folder/Directory does not exist!!!!");

