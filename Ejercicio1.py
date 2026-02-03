notas = [90,70,80,100,20,10]
print (notas)

print ("La cantidad de notas es: ", len(notas))

for i in range(len(notas)):    
    total = sum(notas) / len(notas)
print("El promedio de notas es de",total) 
print ("La nota más alta fue de: ", max(notas))
print ("La nota más baja fue de: ", min(notas))