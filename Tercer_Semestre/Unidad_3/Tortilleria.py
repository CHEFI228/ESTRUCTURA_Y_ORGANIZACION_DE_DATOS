# Autor: Luis Ángel Basilio Ruiz
fila = []

def enqueue (fila, personas):
    fila.append(personas)
    print("Una persona acaba de llegar a la fila")

def dequeue (fila):
    if len(fila) == 0:
        print("No puedes eliminar a nadie, no hay ni una persona en la fila")
    else:
     fila.pop(0)
     print("Una persona acaba de salir de la fila")

def mostrar():
    print("La fila es: ", fila)

while True:
   print("TORTILLERIA-EL-ING-CHEFI")
   print("1. Agregar personas a la fila")
   print("2. Quitar personas de la fila")
   print("3. Mostrar fila")
   print("4. Salir")

   opcion = input("Elige una opcion del menu: ")

   if opcion == "1":
      mostrar()
      persona = input("Asignale un turno a la persona(siguiendo la secuencia de los turnos anteriores): ")
      enqueue(fila, persona)

   elif opcion == "2":
      dequeue(fila)

   elif opcion == "3":
      mostrar()

   elif opcion == "4":
      print("HASTA LUEGO, FUTURO INGENIERO")
      break

   else:
         
         print("ERROR, VUELVE A INTENTARLO CON UNA OPCION DEL MENU")