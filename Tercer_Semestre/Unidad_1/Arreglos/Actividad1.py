# Autor: Luis Ángel Basilio Ruiz
alumno = []

while True:
      print("Menu Principal")
      print("1. Agregar alumno")
      print("2. Insertar alumno")
      print("3. Eliminar alumno por nombre")
      print("4. Eliminar alumno por posicion")
      print("5. Mostrar alumno")
      print("6. Buscar alumno")
      print("7. Salir")

      opcion = input("Selecciona una opcion: ")

      if opcion == "1":
            nombre = input ("Agregar un nuevo alumno: ")
            alumno.append(nombre)

            print("El alumno ah sido agregado correctamente")

      elif opcion == "2":
           nombre = input ("Inserta un nuevo alumno: ")
           posi = int(input("Inserta en la posicion donde va ir el estudiante: "))
           alumno.insert(posi, nombre)
           print("El alumno ah sido insertado correctamente")
           
        
      elif opcion == "3":
        nombre = input("Elimina el alumno por su nombre: ")
        alumno.remove(nombre)

        print("El alumno ah sido eliminado")
          
      elif opcion == "4":
       posicion = int(input("Elimina el alumno por su posicion: "))
       alumno.pop(posicion)

       print("El alumno ah sido eliminado")

      elif opcion == "5":
        print("La lista de alumnos son: ", alumno)

      elif opcion == "6":
          posicion = int(input("Ingresa la posicion de la lista del estudiante que quieras buscar: "))
          nombre = alumno[posicion]
          print("El alunno es: ", nombre)

      elif opcion == "7":
        print("Hasta la proxima futuro Tony Stark 😎")
        break
      
      else: 
       print("Error")