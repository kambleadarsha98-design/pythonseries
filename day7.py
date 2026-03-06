fruits = [ "apple",  "banana", "mango", "orange" ] 

print(fruits[0])
print(fruits[1])

fruits.append("grape") 

print(fruits)

fruits.remove("mango")

print(fruits) 


for fruit in fruits:
    print(" i like " + fruit)
    
print("total"+ str(len(fruits)))    