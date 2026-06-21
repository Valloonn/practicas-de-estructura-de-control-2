#Condicional multiple y anidada

#elif (else if) - agrega ramas intermedias

#Clasificador de calificaciones

nota = float(input("Calificacion (0-10): "))

if nota < 0 or nota > 10:
    print("Calificacion invalida")
elif nota >= 9.0:
    letra = "A - Excelente"
elif nota >= 8.0:
    letra = "B - Bien"
elif nota >= 7.0:
    letra = "C - Suficiente"
elif nota >= 6.0:
    letra = "D - Aprobado Minimo"
else:
    letra = "F - Reprobado"

if 0 <= nota <= 10:
    print(f"nota:  {nota:.1f} -> {letra}")

# Tu turno: Agrega un mensaje que diga cuantos puntos le faltan para subir de letra.
# Por ejemplo, si obtuvo 7.2 (letra C), necesita 0.8 puntos para llegar a la letra B.

nota = float(input("Calificacion (0-10): "))

if nota < 0 or nota > 10:
    print("Calificacion invalida")
elif nota >= 9.0:
    letra = "A - Excelente"
    faltan = 0
elif nota >= 8.0:
    letra = "B - Bien"
    faltan = 9.0 - nota
elif nota >= 7.0:
    letra = "C - Suficiente"
    faltan = 8.0 - nota
elif nota >= 6.0:
    letra = "D - Aprobado Minimo"
    faltan = 7.0 - nota
else:
    letra = "F - Reprobado"
    faltan = 6.0 - nota

if 0 <= nota <= 10:
    print(f"Nota: {nota:.1f} -> {letra}")

    if faltan > 0:
        print(f"Te faltan {faltan:.1f} puntos para subir de letra.")
    else:
        print("Ya tienes la calificacion mas alta.")

# ── Ejercicio 5: if anidado — sistema de acceso ───────────────
USUARIO_CORRECTO    = "admin"
CONTRASENA_CORRECTA = "1234"

usuario    = input("Usuario: ")
contrasena = input("Contraseña: ")

if usuario == USUARIO_CORRECTO:
    # Solo llegamos aquí si el usuario es correcto
    if contrasena == CONTRASENA_CORRECTA:
        print("Acceso concedido. Bienvenido.")
    else:
        print("Usuario correcto pero contraseña incorrecta.")
else:
    print("Usuario no reconocido.")

#Tu turno: Reescribe el Ejercicio  usando una sola condición con and en lugar del if anidado. Luego compara las dos versiones: ¿cuál da mensajes de error más específicos y por qué?

#And
USUARIO_CORRECTO = "admin"
CONTRASENA_CORRECTA = "1234"

usuario = input("Usuario: ")
contrasena = input("Contraseña: ")

if usuario == USUARIO_CORRECTO and contrasena == CONTRASENA_CORRECTA:
    print("Acceso concedido. Bienvenido.")
else:
    print("Usuario o contraseña incorrectos.")

#if
if usuario == USUARIO_CORRECTO:
    if contrasena == CONTRASENA_CORRECTA:
        print("Acceso concedido. Bienvenido.")
    else:
        print("Usuario correcto pero contraseña incorrecta.")
else:
    print("Usuario no reconocido.")

# Considero que con and es mas facil de entender y explicar 