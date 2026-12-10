# Autor: Luis Ángel Basilio Ruiz
#EJEMPLO DEL PROFRESOR
"""
#RECURSIVIDAD
def cuenta_regresiva (n):
    if n <= 0:
        print("Inicio")
    else: 
        print(n)
        cuenta_regresiva(n-1)

cuenta_regresiva(5)

print("--------------------------------------------------")
#SUMA
def sumar(numeros):
    if len(numeros) == 0:
        return 0
    return numeros[0] + sumar(numeros[1:])

print(sumar([1, 2, 3, 4]))

print("---------------------------------------------------")
#FACTORIAL
def factorial(x):
    if x == 0 or x == 1:
        return 1
    return x * factorial(x-1)

print(factorial(3))

print("-----------------------------------------------------")
#PALINDROMO
def palindromo(texto):
    texto = texto.lower().replace(" ","")
    if len(texto) <=1:
        return True
    if texto[0] != texto[-1]:
        return False
    return palindromo(texto[1:-1])

print(palindromo("anita lava la tina"))

print("---------------------------------------------------")

def invertir(texto1):
    if len(texto1) <=1:
        return texto1
    return invertir(texto1[1:]) + texto1

print(invertir("Python"))

print("---------------------------------------------------")

def potencia(base, exponente):
    if exponente == 0:
        return 1
    return base * potencia(base, exponente - 1)
print(potencia(5, 0))
"""
#EJEMPLO MIO CON INTERFAZ DESDE LA TERMINAL
#RECURSIVIDAD, ELIGES UN NUMERO QUE QUIERAS COMENZAR LLEGANDO HASTA 0
def cuenta_regresiva (n):
    if n <= 0:
        print("Inicio")
    else: 
        print(n)
        cuenta_regresiva(n-1)

"--------------------------------------------------"
#SUMA, COMO BIEN LO DICE INGRESAS NUMEROS O ELEMENTOS LOS CUALES QUIERAS SUMAR
def sumar(numeros):
    if len(numeros) == 0:
        return 0
    return numeros[0] + sumar(numeros[1:])

"---------------------------------------------------"
#FACTORIAL, PRODUCTO DE TODOS LOS NUMEROS HASTA EL NUMERO QUE SELECCIONAS
def factorial(x):
    if x == 0 or x == 1:
        return 1
    return x * factorial(x-1)

"-----------------------------------------------------"
#PALINDROMO ES PALABRA, FRASE O NUMERO QUE SE PUEDEN DE DERECHA A IZQUIERA Y IZQUIERDA A DERECHA
def palindromo(texto):
    texto = texto.lower().replace(" ","")
    if len(texto) <=1:
        return True
    if texto[0] != texto[-1]:
        return False
    return palindromo(texto[1:-1])

"---------------------------------------------------"
#INVERTIR, HACER QUE EL TEXTO EMPIECE DESDE LA  PRIMERA PALABRA INCIAL DEL TEXTO QUE INGRESASTE, HASTA LA PALABRA QUE METISTE 
def invertir(texto1):
    if len(texto1) <=1:
        return texto1
    return invertir(texto1[1:]) + texto1[0]

"---------------------------------------------------"
#POTENCIA, LA MULTIPLICACION DEL ELEMENTO POR LAS VECES QUE QUIERES MULTIPLICARLO
def potencia(base, exponente):
    if exponente == 0:
        return 1
    return base * potencia(base, exponente - 1)

"----------------------------------------------------"
#
def suma_numero(n):
    if n <= 0:
        return 0
    return n + suma_numero(n - 1)

"----------------------------------------------------"
#
def sumar_lista(lista):
    if not lista:
        return 0
    return lista[0] + sumar_lista(lista[1:])

"---------------------------------------------------"
#MCD, EL MAXIMO COMUN DIVISOR ENTRE DOS NUMEROS
def mcd(a, b):
    if b == 0:
        return a
    else:
        return mcd(b, a % b)

"---------------------------------------------------"
#Suma de los digitos de un numero
def sumar_digitos(num):
    if num < 10:
        return num
    else:
        return num % 10 + sumar_digitos(num // 10)

"----------------------------------------------------"
#Decimal a binario 
def decimal_binario(dec):
    if dec < 2:
        return str(dec)  
    return decimal_binario(dec // 2) + str(dec % 2)

"=---------------------------------------------------"
#Arbol recorrido inorden 
class Nodo:
    def __init__(self, valor, izq=None, der=None):
        self.valor, self.izq, self.der = valor, izq, der

def recorrer_inorden(nodo):
    if nodo is None:
        return
    recorrer_inorden(nodo.izq)
    print(nodo.valor, end=" ")
    recorrer_inorden(nodo.der)

"----------------------------------------------------"
#Pedir numeros hasta que el usuario ponga un final
def sumar_entradas():
    dato = input("Ingresa un número o escribe fin para terminar: ")
    if dato.lower() == "fin":
        return 0
    return int(dato) + sumar_entradas()

"----------------------------------------------------"
#Contrasena
def pedir_clave(intentos=3):
    if intentos == 0:
        print("Cuenta bloqueada")
        return False
    clave = input(f"Ingresa la contraseña ({intentos} intentos restantes): ")
    if clave == "1234":
        print("Acceso otorgado")
        return True
    return pedir_clave(intentos - 1)

"----------------------------------------------------"
#Eliminar vocales de texto
def eliminar_vocales(texto):
    if not texto:
        return ""
    if texto[0].lower() in "aeiou":
        return eliminar_vocales(texto[1:])
    return texto[0] + eliminar_vocales(texto[1:])
"----------------------------------------------------"

while True:
    print("M E N U - R E C U R S I V I D A D")
    print("1. Cuenta regresiva")
    print("2. Suma")
    print("3. Factorial")
    print("4. Palindromo")
    print("5. Invertir")
    print("6. Potencia")
    print("7. Suma de números")
    print("8. Suma de elementos de una lista")
    print("9. MCD")
    print("10. Suma de digitos")
    print("11. Decimal a binario")
    print("12. Arbol recorrido en inorden")
    print("13. Sumar entradas")
    print("14. Pedir clave")
    print("15. Eliminar vocales")
    print("16. Salir")

    opcion = input("Ingrese una opción: ")

    if opcion == "1":
        numero = int(input("Ingrese un número para la cuenta regresiva: "))
        cuenta_regresiva(numero)

    elif opcion == "2":
        numero1 = int(input("Ingrese el primer elemento para la suma: "))
        numero2 = int(input("Ingrese el segundo elemento para la suma: "))
        print("La suma es: ", sumar([numero1, numero2]))

    elif opcion == "3":
        numero = int(input("Ingrese un número para calcular el factorial: "))
        print("El factorial es: ", factorial(numero))

    elif opcion == "4":
        texto = input("Ingrese un texto para verificar si es palindromo: ")
        print("El texto que ingresaste es: ", palindromo(texto))

    elif opcion == "5":
        texto = input("Ingrese un texto para invertir: ")
        print("El texto invertido es: ", invertir(texto))
        print("El texto original es: ", texto)

    elif opcion == "6":
        base = int(input("Ingrese la base: "))
        exponente = int(input("Ingrese el exponente: "))
        print("La potencia es: ", potencia(base, exponente))

    elif opcion == "7":
        numero = int(input("Ingrese un número positivo para la suma: "))
        print("La suma de los números es:", suma_numero(numero))

    elif opcion == "8":
        p = (input("Ingrese numeros separados por un espacio: "))
        b = [int(x) for x in p.split()]
        print("La suma de los elementos de la lista es:", sumar_lista(b))

    elif opcion == "9":
        a = int(input("Ingrese el primer número: "))
        b = int(input("Ingrese el segundo número: "))
        print("El MCD es:", mcd(a, b))

    elif opcion == "10":
        s = int(input("Ingrese un número: "))
        print("La suma de los dígitos es:", sumar_digitos(s))

    elif opcion == "11":
        d = int(input("Ingresa el numero que quieres convertir: "))
        print("El numero que ingresaste convertido a binario es: ", decimal_binario(d))

    elif opcion == "12":
        izq1= int(input("Ingresa el lado izquierdo: "))
        raiz= int (input("Ingresa la raiz: "))
        der1=int (input("Ingresa el lado derecho: "))
        arbol= Nodo(raiz, Nodo(izq1), Nodo(der1))
        print("El recorrido es:", end=" ")
        recorrer_inorden(arbol)

    elif opcion == "13":
        print ("Total acumulado: ", sumar_entradas())

    elif opcion == "14":
        pedir_clave()

    elif opcion == "15":
        fg= input("Ingresa una palabra o un parrafo: ")
        print (eliminar_vocales(fg))

    elif opcion == "16":
        print("============================")
        print("HASTA LUEGO FUTURO INGENIERO")
        print("============================")
        break
    else:
        print("===================================")
        print("ERROR, ELIGE UNA OPCION DEL 1 AL 16")
        print("===================================")