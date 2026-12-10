# Autor: Luis Ángel Basilio Ruiz
while True:
    print("Menu Principal")
    print("1. Agrega una cancion")
    print("2. Elimina una cancion")

    opcion = input("Selecciona una opcion del menu: ")

    if opcion == "1":
        canciones = []
        for i in range(10):
            Play = input("Ingresa diez canciones: ")
            canciones.append(Play)
        print("Tu lista de canciones es: ", canciones)

    elif opcion == "2":
        valor = input("Ingresa la opcion que quieras eliminar: ")
        canciones.pop(valor)
        print("Tu lista final de musica es: ", canciones)