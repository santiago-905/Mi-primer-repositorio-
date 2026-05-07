#Esto es un comentario de una sola linea
""" Esto es un comenmtario de 
varias lineas"""

#Inicializando variables
nombre="Dilan Santiago Nuñez Donado"
edad=15
estado=True
nota=5.0

#Mostrar el contenido de las variables print()
print(nombre)
print(edad)
print(estado)
print(nota)

#Que tipo de dato contiene cada variabl.
print(type(nombre))
print(type(edad))
print(type(estado))
print(type(nota))

#Vamos a utilizar la funcion input para recojer datos por medio del teclado.
nombre=input("¿como te llamas?")
edad=input("¿cuantos años tienes?")
estado=input("¿estas feliz?")
nota=input("¿que nota sacaste en el examen?")

#Para visualizar que guardamos en las variables anteriores
print("Hola,",nombre,"un gusto conocerte")
print("Tu edad es:",edad)
print("Tu estado es:",estado)
print("Tu nota es:",nota)