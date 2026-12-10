# Autor: Luis Ángel Basilio Ruiz
def push_estatica(pila, elemento):
   if isFull():
        print("No se puede agregar elementos, la pila esta llena")
   else:
        pila.append(elemento)
        print("Se agrego correctamente el elemento")

def peek(pila):
   if isEmpty(pila):
      return "Esta vacia no hay datos"
   return pila[-1]

def isFull():
    return len(pila) == capacidad_maxima

def isEmpty(pila):
    return len(pila) == 0

def pop_estatica(pila):
    if isEmpty(pila):
     print("La pila esta vacia, no se puede eliminar")
     return None
    print("Se elimino correctamente el elemento")
    return pila.pop()

def mostrar_pilaestatica(pila):
        print("La pila es: ", pila)

"----------------------------------------------------------"
mi_pila = []

def push_dinamica(mi_pila, elementos):
    mi_pila.append(elementos)
    print("Se ha agregado correctamente")

def tamaño(mi_pila):
   return len(mi_pila)

def isEmpty(mi_pila):
    return len(mi_pila) == 0

def peek_dinamica(mi_pila):
   if isEmpty(mi_pila):
      return "Esta vacia no hay datos"
   return mi_pila[-1]

def pop_dinamica(mi_pila):
    if isEmpty(mi_pila):
     print("La pila esta vacia, no se puede eliminar")
     return None
    return mi_pila.pop()
    
def mostrar_piladinamica(mi_pila):
   print("La pila es: ", mi_pila)

"---------------------------------------------------------------------------------"

class colaestatica:
    def __init__ (self, capacidad):
     self.capacidad = capacidad
     self.cola = [None] * capacidad
     self.frente = 0
     self.final = 0
     self.tamano = 0

    def enqueue_estatica(self, elemento):
        if self.tamano == self.capacidad:
            print("Error, la cola esta llena")
            return False

        self.cola[self.final] = elemento
        self.final = (self.final + 1) % self.capacidad
        self.tamano += 1
        return True

    def front_estatica(self):
     if self.tamano == 0:
        print("La cola esta vacia")
     else:
        print("El elemento enfrente es:", self.cola[self.frente])

    def rear_estatica(self):
     if self.tamano == 0:
        print("La cola esta vacia")
     else:
        ultimo = (self.final - 1) % self.capacidad
        print("El elemento final es:", self.cola[ultimo])

    def dequeue_estatica(self):
        if self.tamano == 0:
            print("La cola esta vacia, no puedes eliminar")
            return None

        elemento = self.cola[self.frente]
        self.cola[self.frente] = None
        self.frente = (self.frente + 1) % self.capacidad
        self.tamano -= 1
        return elemento

    def mostrar_colaestatica(self):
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

class coladinamica:
    def __init__ (self):
     self.cola = []

    def enqueue_dinamica(self, elemento):
        self.cola.append(elemento)
        print("Se ha agregado correctamente: ", elemento)

    def front_dinamica(self):
       if len(self.cola) == 0:
          print("La cola esta vacia")
       else:
          print("El elemento enfrente es: ", self.cola[0])

    def rear_dinamica(self):
       if len(self.cola) == 0:
          print("La cola esta vacia")
       else: 
          print("El elemento final es: ", self.cola[-1])

    def dequeue_dinamica(self):
           if len(self.cola) == 0:
              print("La cola esta vacia")
           else:
              eliminar = self.cola.pop(0)
              print("Se ha eliminado correctamente: ", eliminar)

    def mostrar_coladinamica(self):
       print(self.cola)

la_cola = coladinamica()

"------------------------------------------------------------------------------"

while True:
    print("M E N U - P R I N C I P A L")
    print("1. Pila")
    print("2. Cola")
    print("3. Salir")

    opcion = input("Ingresa una opcion dentro del menu: ")

    if opcion == "1":
       
       while True:
          print("M E N U - P I L A")
          print("1. Dinamica")
          print("2. Estatica")
          print("3. Salir")

          opcionpila = input("Ingresa una opcion dentro del menu pila: ")

          if opcionpila == "1":
                while True:
                   print("M E N U - P I L A - D I N A M I C A")
                   print("1. Insertar")
                   print("2. Eliminar")
                   print("3. Mostrar")
                   print("4. Tamaño")
                   print("5. Vacio?")
                   print("6. Cima")
                   print("7. Salir")

                   opcionpilaD = input("Ingresa una opcion dentro del menu pila dinamica: ")

                   if opcionpilaD == "1":
                       elementos = (input("Ingresa un elemento: "))
                       push_dinamica(mi_pila, elementos)

                   elif opcionpilaD == "2":
                       pop_dinamica(mi_pila)

                   elif opcionpilaD == "3":
                       mostrar_piladinamica(mi_pila)

                   elif opcionpilaD == "4":
                       print("El tamaño de la pila es: ",tamaño(mi_pila))
                   
                   elif opcionpilaD == "5":
                       print("¿La pila esta vacia?", isEmpty(mi_pila))
                   
                   elif opcionpilaD == "6":
                       print("La cima es: ", peek_dinamica(mi_pila))
                   

                   elif opcionpilaD == "7":
                       print("---------------------------------------------------")
                       print("ESTAS SALIENDO DEL MENU PILA DINAMICA, HASTA LUEGO")
                       print("---------------------------------------------------")
                       break

                   else:
                      print("---------------------------------------------------------")
                      print("!ERROR! SELECCIONA UNA OPCION DEL MENU PILA DINAMICA(1-7)")
                      print("---------------------------------------------------------")

          elif opcionpila == "2":
                
                capacidad_maxima = int(input("Ingresa la capacidad maxima de la pila: "))
                pila = []

                while True:
                   print("M E N U - P I L A - E S T A T I C A")
                   print("1. Insertar")
                   print("2. Eliminar")
                   print("3. Mostrar")
                   print("4. Cima")
                   print("5. Lleno?")
                   print("6. Vacio?")
                   print("7. Salir")

                   opcionpilaE = input("Ingresa una opcion dentro del menu estatica: ")

                   if opcionpilaE == "1":
                       elemento = (input("Ingresa el elemento a agregar: "))
                       push_estatica(pila, elemento)

                   elif opcionpilaE == "2":
                       pop_estatica(pila)

                   elif opcionpilaE == "3":
                       mostrar_pilaestatica(pila)

                   elif opcionpilaE =="4":
                       print("La cima es: ", peek(pila))
                       print(pila)
                   
                   elif opcionpilaE =="5":
                       print("¿La pila esta llena?", isFull())
                       print(pila)
                   
                   elif opcionpilaE =="6":
                       print("¿La pila esta vacia?", isEmpty(pila))
                       print(pila)

                   elif opcionpilaE == "7":
                       print("---------------------------------------------------")
                       print("ESTAS SALIENDO DEL MENU PILA ESTATICA, HASTA LUEGO")
                       print("---------------------------------------------------")
                       break

                   else:
                      print("----------------------------------------------------------")
                      print("!ERROR! SELECCIONA UNA OPCION DEL MENU PILA ESTATICO(1-4)")
                      print("----------------------------------------------------------")

          elif opcionpila == "3":
              print("---------------------------------------------")
              print("ESTAS SALIENDO DEL MENU PILA, HASTA LUEGO")
              print("---------------------------------------------")
              break

          else:
              print("-------------------------------------------------")
              print("!ERROR! SELECCIONA UNA OPCION DEL MENU PILA(1-3)")
              print("-------------------------------------------------")
              
    elif opcion == "2":
       while True:
        print("M E N U - C O L A")
        print("1. Dinamica")
        print("2. Estatica")
        print("3. Salir")
       
        opcioncola = input("Ingresa una opcion dentro del menu cola: ")

        if opcioncola == "1":
            while True:
                print("M E N U - C O L A - D I N A M I C A")
                print("1. Insertar")
                print("2. Eliminar")
                print("3. Mostrar")
                print("4. Front")
                print("5. Rear")
                print("6. Salir")

                opcioncolaD = input("Ingresa una opcion dentro del menu cola dinamica: ")

                if opcioncolaD == "1":
                    elemento = input("Ingresa un valor separado por espacio: ")
                    separado = elemento.split()
                    
                    for dina in separado:
                     la_cola.enqueue_dinamica(dina)

                elif opcioncolaD == "2":
                    la_cola.dequeue_dinamica()

                elif opcioncolaD == "3":
                     print("La cola dinamica es:")
                     la_cola.mostrar_coladinamica()

                elif opcioncolaD == "4":
                     la_cola.front_dinamica()
                        
                elif opcioncolaD == "5":
                     la_cola.rear_dinamica()

                elif opcioncolaD == "6":
                    print("----------------------------------------------------")
                    print("ESTAS SALIENDO DEL MENU COLA DINAMICA, HASTA LUEGO")
                    print("----------------------------------------------------")
                    break
                
                else:
                    print("---------------------------------------------------------")
                    print("!ERROR! SELECCIONA UNA OPCION DEL MENU COLA DINAMICA(1-4)")
                    print("---------------------------------------------------------")
        
        elif opcioncola == "2":
            
            capacidad= int(input("Ingresa la capacidad maxima de la cola: "))
            mi_cola = colaestatica(capacidad)

            while True:
                print("M E N U - C O L A - E S T A T I C A")
                print("1. Insertar")
                print("2. Eliminar")
                print("3. Mostrar")
                print("4. Front")
                print("5. Rear")
                print("6. Salir")

                opcioncolaE = input("Ingresa una opcion dentro del menu cola estatica: ")

                if opcioncolaE == "1":
                    agregar = input("Ingresa el elemento: ")
                    mi_cola.enqueue_estatica(agregar)

                elif opcioncolaE == "2":
                    mi_cola.dequeue_estatica()

                elif opcioncolaE == "3":
                     mi_cola.mostrar_colaestatica()

                elif opcioncolaE == "4":
                     mi_cola.front_estatica()
                
                elif opcioncolaE == "5":
                     mi_cola.rear_estatica()
                     
                elif opcioncolaE == "6":
                    print("---------------------------------------------------")
                    print("ESTAS SALIENDO DEL MENU COLA ESTATICA, HASTA LUEGO")
                    print("---------------------------------------------------")
                    break
                                    
                else:
                    print("---------------------------------------------------------")
                    print("!ERROR! SELECCIONA UNA OPCION DEL MENU COLA ESTATICA(1-4)")
                    print("---------------------------------------------------------")
        
        elif opcioncola == "3":
            print("------------------------------------------")
            print("ESTAS SALIENDO DEL MENU COLA, HASTA LUEGO")
            print("------------------------------------------")
            break
        
        else:
            print("------------------------------------------------")
            print("!ERROR! SELECCIONA UNA OPCION DEL MENU COLA(1-3)")
            print("------------------------------------------------")

    elif opcion == "3":
       print("----------------------------")
       print("HASTA LUEGO FUTURO INGENIERO")
       print("----------------------------")
       break

    else:
       print("-----------------------------------------------------")
       print("!ERROR! SELECCIONA UNA OPCION DEL MENU PRINCIPAL(1-3)")
       print("-----------------------------------------------------")