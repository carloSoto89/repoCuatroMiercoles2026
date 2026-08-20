import random
def registrar_empleados(numero_empleados):
    empleados=[]
    for _ in range(numero_empleados):
        empleado={
            "nombre":input("Digitar tu nombre"),
            "correo":input("Digitar tu correo"),
            "contraseña":input("Digitar tu contraseña"),
            "cargo":input("Digitar tu cargo")
        }
        empleados.append(empleado)
    return empleados
   
def generar_medidas(numero_medidas): 
    medidas=[]
    for _ in range(numero_medidas):
        medida=random.randint(0,450)
        medidas.append(medida)
    return medidas   

def calcular_promedio(medidas): 
    promedio=sum(medidas/len(medidas))
    return promedio
def evaluar_promedio(promedio):
    if promedio>0 and promedio<=250:
        return"Apagar turbinas y operer al 50%"
    elif promedio>250 and promedio<=450:
        return "Operando con normalidad":
    elif promedio>450:
        return"alarma encendida"

