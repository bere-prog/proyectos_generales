print("hola mundo con Python")
#LISTAS
#Declaracion de la lista e imprimir
a=[]
print(a)
a=["hola","buenos dias","saludos"]
print(a)
print(a[1])

#modificar listas
a[0]="hello"
print(a)
a.append("buongiorno")#agrega al final de la lista
print(a)
a.insert(1,"hola")#agrega un elemento en la posicion 1
print(a)
#borrar un elemento de la lista
a.pop()#elimina el ultimo elemento de la lista
print(a)
a.remove("buenos dias")#borra el elemento que pasamos como parametro
print(a)
a.clear()#borra todos los elementos
print(a)
print()
print()
print()
print()

#funciones
a=["buenos dias","nice day","buongiorno","buongiorno"]
print(a)
#contar un elemento de la lista
print(a.count("buongiorno"))
#contar todos los elementos de la lista
print(len(a))
#contar en que posicion esta un elemento
print(a.index("nice day"))
#ordenar datos numericos
a=[8,5,3,10]
a.sort()
print(a)
