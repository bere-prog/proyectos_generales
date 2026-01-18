#diccionarios
#crear y mostrar diccionarios
a={}
print(a)
#clave-valor
a={
    "nombre":"Einstein",
    "edad":70,
    "domicilio":"av.la palma 125",
    "telefono":"4271292000"
}
print()
print(a["nombre"])

#modificar un valor del diccionario
a["edad"]=60
print(a)

#borrar un elemento de un diccionario
del a["edad"]#borra el elemento que pasamos como parametro
print(a)
a.pop("nombre")#borra el elemento que pasamos como parametro
print("borra nombre",a)
a.popitem()#borra el ultimo elemento
print("borra el ultimo elemento",a)
#agregar un elemento al diccionario
a["titulo"]="ing. en fisica"
print(a)


a.keys()#entrega las claves
a.values()#entregs los valores
a.items()#entrega clave-valor

#print(a.keys())
for clave in a.keys():
    print(clave)

for valor in a.values():
    print(valor)

for clave,valor in a.items():
    print(clave,"-",valor)



   # ... (tu código inicial de 'a' está bien)

b = [
    {
        "nombre": "Einstein",
        "edad": 70,
        "domicilio": "av.la palma 125",
        "telefono": ["4271296000", "4271297000", "4271298000"]
    },
    {
        "nombre": "Newton",
        "edad": 50,
        "domicilio": "av.la palma 125",
        "telefono": ["4271293000"] # CAMBIO: Se puso entre [] para que sea lista
    },
    {
        "nombre": "Pascal",
        "edad": 60,
        "domicilio": "av.la palma 125",
        "telefono": "4271294000"
    },
]
#agrega un diccionario a la lista
b.append({
    "nombre": "Berenice",
    "edad": 19,
    "domicilio": "Girasoles 6",
    "telefono": "4274091089"
})
print(b)
#agrega un elemento a newton
b[1]["telefono"].append("4271960898")
print("Lista con Newton actualizado:", b[1])

# Borrar el último elemento 
b.pop()
print(b)

# Modificar edad de Einstein
b[0]["edad"] = 90
print(b)
#mostrar el segundo telefono de einstein
print("Segundo teléfono de Einstein:", b[0]["telefono"][1])