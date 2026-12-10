# Autor: Luis Ángel Basilio Ruiz
"""
def suma_numero(n):
    if n <= 0:
        return 0
    return n + suma_numero(n - 1)

x = int(input("Ingrese un número positivo: "))
print(suma_numero(x))
"==============================================="
#Sumar elementos de una lista
def sumar_lista(lista):
    if not lista:
        return 0
    return lista[0] + sumar_lista(lista[1:])
print(sumar_lista([10, 20, 30, 40]))

p = (input("Ingrese numeros separados por un espacio: "))
b = [int(x) for x in p.split()]
print(sumar_lista(b))

"=========================================================="

#mcd
def mcd(a, b):
    if b == 0:
        return a
    else:
        return mcd(b, a % b)
    
a = int(input("Ingrese el primer número: "))
b = int(input("Ingrese el segundo número: "))
print("El MCD es:", mcd(a, b))

"=========================================================="
#Suma de los digitos de un numero
def sumar_digitos(num):
    if num < 10:
        return num
    else:
        return num % 10 + sumar_digitos(num // 10)

s = int(input("Ingrese un número: "))
print("La suma de los dígitos es:", sumar_digitos(s))

"========================================================="
#DECIMAL A BINARIO
def decimal_binario(dec):
    if dec < 2:
        return str(dec)
    return decimal_binario(dec // 2) + str(dec % 2)

deci = int(input("Ingresa un numero decimal: "))
print(decimal_binario(deci))

"=========================================================="
#Arbol recorrido inorden
class Nodo:
     def _init_(self, valor, izq=None, der=None):
         self.valor, self.izq, self.der =valor, izq, der

def recorrer_inorden(nodo):
    if nodo is None:
        return 
    recorrer_inorden(nodo.izq)
    print (nodo.valor, end=" ")
    recorrer_inorden(nodo.der)

izq1= int(input("Ingresa el lado izquierdo: "))
raiz= int (input("Ingresa la raiz: "))
der1=int (input("Ingresa el lado derecho: "))
arbol= Nodo(raiz, Nodo(izq1), Nodo(der1))
recorrer_inorden(arbol)

"=========================================================="
#Pedir numeros hasta que el usuario finalice
def sumar_entradas():
    dato = input("Ingrese un número (o 'fin' para terminar): ")
    if dato.lower() == 'fin':
        return 0
    return int(dato) + sumar_entradas()
print("Total acumulado:", sumar_entradas())

"=========================================================="
#Validar contrasena con intentos limitados
def pedir_clave(intentos = 3):
    if intentos == 0:
        print("Cuenta bloqueada")
        return False
    clave = input(f"Ingresa la contrasena ({intentos}) intentos: ")
    if clave == "1234":
        print("Acceso otorgado")
        return True
    return pedir_clave(intentos - 1)
pedir_clave()
"""
"============================================================"
#Eliminar vocales de un texto
def eliminar_vocales(texto):
    if not texto:
        return ""
    if texto[0].lower() in "aeiou":
        return eliminar_vocales(texto[1:])
    return texto[0] + eliminar_vocales(texto[1:])
fg = input("Ingresa una palabra o un parrafo: ")
print(eliminar_vocales(fg))