#CICLO WHILE - Repite un bloque MIENTRAS una condicion sea True. Se usa cuando NO sabes de antemano cuantas veces necesitas repetir - el numero
# de repeticiones depende de lo que ocurra durante la ejecucion

#Regla critica: algo dentro del while DEBE cambiar en cada iteracion para que la condicion eventualmente sea False. Sin eso, el ciclo nunca termina

#Ejercicio - while basico: contador y acumulador

N = int(input("Suma del 1 hasta: "))
i = 1 #Contador - empieza en 1
suma = 0 #Acumulador - empieza en 0

while i <= N:
    suma = suma + i
    i = i + 1

print(f"Suma de 1 a {N}: {suma}")

#Verificacion matematica: N*(N+1)/2
formula = N * (N +1) //2
print(f"Verificacion con formula: {formula}")

#Tu turno: Reescribe el ejercicio usando for en lugar de while. ¿Cual version es mas natural para este problema? Explica por que con tus
# palabras

N = int(input("Suma del 1 hasta: "))
suma = 0

for i in range(1, N + 1, 1):
    suma = suma + i 

print(f"Suma de 1 a {N}: {suma}")

formula = N * (N+1) //2
print(f"Verificacion con formula: {formula}")

#Ejercicio - while para validar entrada: el patron de reintento-

nota = float(input("Calificacion (0-10):"))

while nota < 0 or nota > 10:
    print("Calificacion invalida. Debe ser entre 0 y 10")
    nota = float(input("Calificacion (0-10)"))

print(f"Calificacion registrada: {nota:.1f}")
print("")

#While True + break
while True:
    edad = int(input("Tu edad (1-80): "))
    if 1 <= edad <= 80:
        break
    print("Edad invalida, intenta de nuevo.")

print(f"Edad registrada: {edad}")

#Tu turno: Crea un programa que pida al usuario adivinar un numero secreto (define tu el numero con una constante). Con while, sigue pidiendo
# hasta que lo adivine e imprime cuantos intentos necesito.
NUMERO_SECRETO = 7

intentos = 0
numero = 0

while numero != NUMERO_SECRETO:
    numero = int(input("Adivina el número secreto: "))
    intentos += 1

    if numero != NUMERO_SECRETO:
        print("Incorrecto. Inténtalo de nuevo.")

print(f"¡Correcto! Adivinaste el número en {intentos} intento(s).")