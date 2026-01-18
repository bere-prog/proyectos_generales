#TUPLAS
#no son modificables
#crear y mostrar tuplas
a=()
print(a)
a=("hello","hola","hallo","hallo")
print(a)
#mostrar un elemento de la tupla
print(a[1])

#modificar elementos de una tupla
#a[0]="bonjour"

#funciones
print(a.count("hallo"))#contar cuantas veces se repite el elemento
print(len(a))#contar cuantos elementos tiene una tupla
print(a.index("hola"))#regresa la posicion del elemento que pasamos como parametro
