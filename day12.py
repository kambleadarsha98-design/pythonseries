with open("note.txt" ,"w") as file:
 file.write(input("enter your details \n"))
 file.write(input("enter you name \n"))
 
  
# Opens and reads the file
with open("notes.txt", "r") as file:
    content = file.read()
    print(content)
    
    
    # Adds to existing file without deleting
with open("notes.txt", "a") as file:
    file.write("This line was added later!\n")