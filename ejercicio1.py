# Python usa la sangria (Espacios al inicio de la linea) para delimitar los bloques de codigo. {}
# Pythong usa 4 espacios por nivel. Esta es la diferencia visual mas importante entre python y otros
# Lenguajes.

# if condicion:
#    instruccion1
# else
#    instruccion2

# Toda estructura de control termina su primera linea con dos puntos ":". Los dos puntos le dicen a 
# Python: el bloque de esta estructura comienza en la siguiente linea. Si se omiten, Python genera
# SyntaxError: expected ":"

#= asignar un valor
#== comparar dos valores igual que
#!= Diferente de
#> Mayor que / >= Mayor o igual
#< Menor que / <= Menor o igual
# and Ambas condiciones True / or Al menos una es true / not Negacion logica

# If ejecuta un bloque unicamente si la condicion es True.
# Si la condicion es False, el bloque se salta por completo y el programa continua
# Solo tiene una rama posible

# SI condicion ENTONCES
#   Instruccion
# FIN SI
#   SI FALSE -> Se omite el bloque

#Ejercicio 1
nota = 8.5

if nota >=  6.0:
    print("El alumno aprobo")

print("Fin del programa")

#CONDICION DOBLE - IF/ELSE
#El else garantiza que SIEMPRE se ejecuta algo. Sin importar si la condicion es true or false, el programa
#Toma uno de los dos caminos, pero nunca quedan casos sin respuesta.

#Ejercicio 2

CALIFICACION_MINIMA = 7.0

nota = float(input("Ingresa tu calificacion"))

if nota >= CALIFICACION_MINIMA:
    print(f"Aprobado con {nota:.1f}")
else:
    print(f"Reprobado con {nota:.1f}")
    faltaron = CALIFICACION_MINIMA - nota
    print(f"Te faltaron {faltaron:.1f} puntos para aprobar")

#Condiciones compuestas: and / or en accion

edad = int(input("Tu edad:"))
tiene_ine = input("¿Tienes INE (si/no): ")

if edad >= 18 and tiene_ine == "si":
    print("Puedes votar")
else:
    print("No puedes votar aun")

# Validacion de rango con "and" y "or"
calificacion = float(input("Calificacion (0-10)"))
if calificacion <0 or calificacion >10:
    print("Calificacion fuera de rango")
else:
    print(f"Calificacion registrada: {calificacion:.1f}")

# Tu turno: Crea una condicion que verifique si un año es bisiesto. Un año es bisiesto si es divisible
# entre 4, Y si es divisible entre 100, tambien debe ser divisible entre 400. Pista: usa el operador % (modulo)

año = int(input("Ingresa un año: "))

if (año % 4 == 0) and ((año % 100 != 0) or (año % 400 == 0)):
    print("Es un año bisiesto")
else:
    print("No es un año bisiesto")