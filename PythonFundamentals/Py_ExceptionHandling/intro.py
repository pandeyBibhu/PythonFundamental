####Exception is method or process which can distrupt the workinf flow or executional flow of current code.
#To handle the exception in pYthion we can use try and except block.
##try and except block where we can write code under "try" block where and exception can occur
#We can use except block to handle the exception might be raised in try block

# a=10;
# b=0
# c=a/b;
# print(c);

#Now if we write above code try and except block
a=10;
b=0;
try:
    c=a/b;
except:
    print("dividend cannot divide by divisor=0")
    print("rest of the execution flow")
#######
print("\n-----Using list/arrat for exception handling-----\n")
list1=["Bibhu","Richa","Jayant","Niti"]
try:
 for i in range(5):
            print("element and index from list is ",i,list1[i]);
except:
     print("Index out of range!!!!!")
    

##Raise exception:
#In this type of exception, we manually trigger the exception.Like in pyython.If we 
#want o to raise specific type of exception then we have to raise custom exception even there is no issue in the code.
#To raise this exception we have to use "raise" keyword.
#Syntax:
#raise ExceptionType("this is custom exception!!!!!")
print("\n----Using raise exception-----------\n")
a=[1,2,3,4,5]
if len(a) >3:
     raise Exception(f"Length of the given list must be leass than or equal to 4 or {len(a)}");


if 8 not in a:
     raise Exception(f"Element not found")
     