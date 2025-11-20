nombre='cielo'
print(nombre[0]) 
if nombre[0]=="j":
    print (nombre)

# parámetro
def saludar():
    print("holaa.")
saludar()

# dos parámetro
def sumar(a, b):
    print("La suma es:", a + b)
sumar(3, 5)

# retorno
def cuadrado(num):
    return num * num

resultado = cuadrado(4)
print(resultado)

# recibe una lista
def mostrar_lista(lista):
    print("la lista es:", lista)

mostrar_lista("fresa, sandia, papaya")

# retorna una lista 
def pares_hasta(n):
    lista_pares = []
    for i in range(n + 1):
        if i % 2 == 0:
            lista_pares.append(i)
    return lista_pares

print(pares_hasta(10))

# valor por defecto 
def saludar(nombre="Invitado"):
    print("helloo", nombre)

saludar()        
saludar("Zora")  

# cantidad arg
def sumar_todos(*numeros):
    total = 0
    for n in numeros:
        total += n
    print("La suma total es:", total)

sumar_todos(1, 2, 3, 4, 5)

#
def contar_vocales(texto):
    vocales = 0
    for c in texto.lower():
        if c in "aeiou":
            vocales += 1
    return vocales

print(contar_vocales("world"))


