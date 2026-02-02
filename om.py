#opps
#inheritance -> pass down properties class to child class
#polymorphism -> many forms 
#encapsulation -> restrict access to methods and variables
#abstraction -> hide complexity and show only essential features        



#file handling
#from concurrent.interpreters import create


#file = open ()
#create->x
#read->r
#write->w
#append->a
#read and write->r
#write and read->w+
#append and read->a+   
#write binary->wb

file=open("image.png","rb")
content=file.read()
file.close()

print(content)#binary data of image 

