student = {
 "name" : "Adarsh" ,
 "age" : 27 , 
 "language" : "python", 
 "grade" : "A"   
}
 
print(student)   

print(student["name"])    
print(student["age"])    
print(student["language"])


student["city"] = "mumbai" 
   
print(student)

del student["grade"]
print(student)
  
  

# Looping through dictionary
for key, value in student.items():
    print(f"{key} : {value}") 
    
    
print("name" in student)      # True
print("score" in student)  

      