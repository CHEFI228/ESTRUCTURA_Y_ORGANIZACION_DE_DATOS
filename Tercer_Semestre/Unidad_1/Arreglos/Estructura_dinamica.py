# Autor: Luis Ángel Basilio Ruiz
#estructura estatica
capacidad = 1
azteca = []
print("Los aficionados son: ",azteca)

numero = int(input("Ingresa cuantos aficionados agregar: "))
for i in range(numero):


 if len(azteca) < capacidad: 
    nombre = input("Ingresa un nuevo aficionado: ")
    azteca.append(nombre)
 else:
    print("No hay lugar disponible")

print("los aficionados finales son: ",azteca)

print("---------------------------------------------------------------")

#estructura dinamica
tics = []
tics.append("jose")

print(tics)
tics.append("guadalupe")

print("Datos agregados desapues", tics)

print("----------------------------------------------------------------")
tics1=[]
def insertar():

 nombres = int(input("Ingresa cuantos estudiantes deseas agregar: "))
 for i in range(nombres):
   alumnos = input("Ingresa el nombre: ")
   tics1.append(alumnos)
 print(tics1)

insertar()
print(tics1)

while True:
 print("Deseas agregar otro nombre")
 print("1.- si   ")
 print("2.- no")

 opcion = input("SELECCIONA UNA OPCION: ")

              
 if opcion == "1":
   insertar()
   break
 elif opcion == "2":
  print("tu lista de alumnos es: ",tics1)
 

  break
 else:
     print("VALOR INCORRECTO")