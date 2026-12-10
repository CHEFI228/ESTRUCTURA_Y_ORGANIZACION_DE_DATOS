# Autor: Luis Ángel Basilio Ruiz
#ESTABLECES UN LIMITE DONDE TU ELIGES CUANTOS ELEMENTOS ENTRAN A LA COLA
class colaestatica:
    def __init__ (self, capacidad):
     self.capacidad = capacidad
     self.cola = [None] * capacidad
     self.frente = 0
     self.final = 0
     self.tamano = 0

#AGREGAR ELEMENTOS A LA COLA ESTATICA, SI QUIERES AGREGAR UN ELEMENTO MAS DESPUES DEL LIMITE MANDARA ERROR
    def enqueue_estatica(self, elemento):
        if self.tamano == self.capacidad:
            print("Error, la cola esta llena")
            return False

        self.cola[self.final] = elemento
        self.final = (self.final + 1) % self.capacidad
        self.tamano += 1
        return True

#MUESTRA EL PRIMER ELEMENTO QUE ENTRO A LA COLA ESTATICA
    def front_estatica(self):
           #SI LA COLA ES IGUAL A 0 QUIERE DECIR QUE ESTA VACIA Y NO MOSTRARA NADA
           if len(self.cola) == 0:
              print("La cola esta vacia")
           else:
            #EL ELEMENTO QUE ESTE EN LA POSICION CERO SERA EL PRIMER ELEMENTO QUE ENTRO A LA COLA1
              print("El elemento enfrente es: ", self.cola[0])

#MUESTRA EL ULTIMO ELEMENTO QUE ENTRO AL FINAL
    def rear_estatica(self):
           if len(self.cola) == 0:
              print("La cola esta vacia")
           else: 
              print("El elemento final es: ", self.cola[-1])

#ELIMINAR EL ULTIMO ELEMENTO QUE ENTRO A LA COLA
    def dequeue_estatica(self):
        if self.tamano == 0:
            print("La cola esta vacia, no puedes eliminar")
            return None

        elemento = self.cola[self.frente]
        self.cola[self.frente] = None
        self.frente = (self.frente + 1) % self.capacidad
        self.tamano -= 1
        return elemento

#MUESTRA EL ORDEN EN QUE ENTRARON LOS ELEMENTOS A LA COLA
    def mostrar_estatica(self):
        if self.tamano == 0:
            print("La cola esta vacia")
            return
        elementos = []
        indice = self.frente
        for _ in range (self.tamano):
            elementos.append(self.cola[indice])
            indice = (indice + 1) % self.capacidad

        print("La cola ordenada es: ", elementos)

"----------------------------------------------------------"
#DENTRO DE LA COLA DINAMICA NO LLEGA A TENER LIMITE, PUEDES PONER LOS ELEMENTOS QUE TU QUIERAS
class coladinamica:
    def __init__ (self):
     self.cola = []

#AGREGAR ELEMENTOS A LA COLA
    def enqueue_dinamica(self, elemento):
        self.cola.append(elemento)
        print("Se ha agregado correctamente: ", elemento)

#MUESTRA EL PRIMER ELEMENTO QUE ENTRO DENTRO DE LA COLA
    def front_dinamica(self):
       if len(self.cola) == 0:
          print("La cola esta vacia")
       else:
          print("El elemento enfrente es: ", self.cola[0])

#MUESTRA EL ULTIMO ELEMENTO QUE ENTRO A LA COLA
    def rear_dinamica(self):
       if len(self.cola) == 0:
          print("La cola esta vacia")
       else: 
          print("El elemento final es: ", self.cola[-1])

#ELIMINA EL ULTIMO ELEMENTO QUE ENTRO A LA COLA
    def dequeue_dinamica(self):
           if len(self.cola) == 0:
              print("La cola esta vacia")
           else:
              eliminar = self.cola.pop(0)
              print("Se ha eliminado correctamente: ", eliminar)

#MUESTRA EL ORDEN EN QUE INGRESASTE LOS ELEMENTOS DENTRO DE LA COLA
    def mostrar_dinamica(self):
       print(self.cola)

la_cola = coladinamica()

while True:
    print("M E N U - P R I N C I P A L")
    print("1. Cola estatica")
    print("2. Cola dinamica")
    print("3. Salir")

    opcion = input("Ingresa una opcion dentro del menu: ")

    if opcion == "1":
       
       capacidad= int(input("Ingresa la capacidad maxima de la cola: "))
       mi_cola = colaestatica(capacidad)

       while True:
          print("M E N U - E S T A T I C A")
          print("1. Agregar")
          print("2. Front")
          print("3. Rear")
          print("4. Eliminar")
          print("5. Mostrar")
          print("6. Salir")

          opcion1 = input("Ingresa una opcion dentro del menu estatica: ")

          if opcion1 == "1":
             #INGRESAS ELEMENTOS A LA COLA DE ACUERDO A LA CAPACIDAD QUE LE DISTE A LA COLA
                agregar = input("Ingresa el elemento: ")
                mi_cola.enqueue_estatica(agregar)

          elif opcion1 == "2":
             mi_cola.front_estatica()

          elif opcion1 == "3":
             mi_cola.rear_estatica()

          elif opcion1 == "4":
             mi_cola.dequeue_estatica()

          elif opcion1 == "5":
             mi_cola.mostrar_estatica()

          elif opcion1 == "6":
             print("---------------------------------------------")
             print("ESTAS SALIENDO DEL MENU ESTATICO, HASTA LUEGO")
             print("---------------------------------------------")
             break

          else:
            print("-----------------------------------------------------")
            print("!ERROR!-SELECCIONA UNA OPCION DEL MENU ESTATICO(1-6)")
            print("-----------------------------------------------------")

    elif opcion == "2":
       while True:
        print("M E N U - D I N A M I C A")
        print("1. Agregar")
        print("2. Front")
        print("3. Rear")
        print("4. Eliminar")
        print("5. Mostrar")
        print("6. Salir")
       
        opcion2 = input("Ingresa una opcion dentro del menu dinamcia: ")

        if opcion2 == "1":
           #PUEDES AGREGAR ELEMENTOS A LA COLA DEJANDO ESPACIOS
           elemento = input("Ingresa un valor separado por espacio: ")
           separado = elemento.split()

           for dina in separado:
            la_cola.enqueue_dinamica(dina)
        
        elif opcion2 == "2":
           la_cola.front_dinamica()
        
        elif opcion2 == "3":
           la_cola.rear_dinamica()
        
        elif opcion2 == "4":
           la_cola.dequeue_dinamica()
        
        elif opcion2 == "5":
           la_cola.mostrar_dinamica()
        
        elif opcion2 == "6":
            print("---------------------------------------------")
            print("ESTAS SALIENDO DEL MENU DINAMICO, HASTA LUEGO")
            print("---------------------------------------------")
            break
        
        else:
            print("-----------------------------------------------------")
            print("!ERROR!-SELECCIONA UNA OPCION DEL MENU DINAMICO(1-6)")
            print("-----------------------------------------------------")

    elif opcion == "3":
       print("----------------------------")
       print("HASTA LUEGO FUTURO INGENIERO")
       print("----------------------------")
       break

    else:
       print("-----------------------------------------------------")
       print("!ERROR!-SELECCIONA UNA OPCION DEL MENU PRINCIPAL(1-3)")
       print("-----------------------------------------------------")