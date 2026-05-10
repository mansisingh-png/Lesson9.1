str=input("enter your word ")
char=input("enter your alphabet ")

count=0
i=0
while (i<len(str)):
    if (str[i]==char):
      count=count+1
    i=i+1
    
print("the total n umber of times char has occured is " , count)
    
