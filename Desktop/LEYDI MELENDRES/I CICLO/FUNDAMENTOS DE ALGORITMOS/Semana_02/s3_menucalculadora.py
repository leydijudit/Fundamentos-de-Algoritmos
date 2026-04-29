print ("######## MENU CALCULADORA ########")
print ("Menu de operaciones : ")
print ("1. SUMA")
print ("2. RESTA")
print("3. MULTIPLICACION")
print("4. DIVISION")
print(" ")
respuesta = 0.0
a = float(input("Ingrese primer numero : "))
b = float(input("Ingrese segundo numero : "))
opc = float(input("Ingrese la opcion : "))
match opc:
    case 1:
        respuesta = a+b
        print("RESULTADO : ", respuesta)
    case 2:
        respuesta = a-b
        print("RESULTADO : ", respuesta)
    case 3:
        respuesta = a*b
        print("RESULTADO : ", respuesta)
    case 4:
        respuesta = a/b
        print("RESULTADO : ", respuesta)
    case _:
        print ("ESTA OPCIÓN NO EXISTE")
        respueta = "ERROR"


# print ("######## MENU CALCULADORA ########")
# print ("Menu de operaciones : ")
# print ("1. SUMA")
# print ("2. RESTA")
# print("3. MULTIPLICACION")
# print("4. DIVISION")
# print(" ")
# respuesta = 0.0
# a = float(input("Ingrese primer numero : "))
# b = float(input("Ingrese segundo numero : "))
# opc = float(input("Ingrese la opcion : "))
# match opc:
#     case 1:
#         respuesta = a+b
#     case 2:
#         respuesta = a-b
#     case 3:
#         respuesta = a*b
#     case 4:
#         respuesta = a/b
#     case _:
#         print ("ESTA OPCIÓN NO EXISTE")
#         respueta = "ERROR"
# print("RESULTADO : ", respuesta)