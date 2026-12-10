def pedir_numero(mensaje):
    while True:
        try:
            texto = input(mensaje).strip().lower()
            if texto in ["inf", "nan", "+inf", "infinity", "+infinity", "+nan", "-nan"]:
                print("Ese valor no es un monto válido")
                continue
            numero = float(texto)
            if numero <= 0:
                print("El monto debe ser mayor que 0")
                continue      
            return numero                    
        except ValueError:
            print("Eso no es una cantidad, ingrese un valor")

def confirmar(mensaje):
    while True:
        respuesta = input(mensaje).strip().lower()
        if respuesta == "si":
            return True
        if respuesta == "no":
            return False
        print("Respuesta(Si/No)")
def avisos_privacidad():
    print("Este programa es de control de gastos.")
    print("Solo registra montos de gastos, nada más.")
    print("Con ellos calcula el total, el promedio, el mayor y el menor, mientras el programa esté abierto.")
    print("Tus datos no se envían a ningún lado.")
    return confirmar("¿Aceptas? (Si/NO): ")

def agregar(registros, folio, monto):
    registro_nuevo = [folio, monto]
    registros.append(registro_nuevo)

def total_gastos(registros):
    total = 0
    for registro in registros:
        total = total + registro[1]
    return total

def promedio_gastos(registros):
    if not registros:
        return 0
    suma = total_gastos(registros)
    return round(suma / len(registros), 2)
def mayor_gastos(registros):
    if not registros:
        return 0
    record = registros[0][1]
    for registro in registros:
        if registro[1] > record:
            record = registro[1]
    return record
def menor_gastos(registros):
    if not registros:
        return 0
    record = registros[0][1]
    for registro in registros:
        if registro[1] < record:
            record = registro[1]
    return record
def calculadora_ahorro(registros):
    ingreso = pedir_numero("Ingrese el dinero recibido semanalmente: ")
    meta = pedir_numero("Ingrese la meta a alcanzar: ")
    semanas = pedir_numero("Ingrese las semanas para alcanzar la meta de ahorro: ")
    gastado = total_gastos(registros)
    ahorras =  ingreso - gastado
    necesitas = meta / semanas
    if ahorras >= necesitas:
        print("Vas bien, te sobran", ahorras - necesitas, "por semana")
    else:
        print("Te falta", necesitas - ahorras, "por semana")    

if avisos_privacidad():
    registros = []
    while True:
        print("1 Agregar gasto / 2 Total / 3 Promedio / 4 Mayor / 5 Menor / 6 Borrar todo / 7 Calculadora de ahorro / 8 Salir /")        
        opcion = input("Opción. ").strip().lower()
        if opcion not in ["1", "2", "3", "4", "5", "6", "7", "8"]:
            print("Opción invalida, ingrese una opcion mostrada")
            continue
        if opcion == "8":
            print("Sesión Cerrada")
            break
        
        if opcion == "1":
            folio = input("Folio: ").strip()
            monto = pedir_numero("Monto del gasto: ")
            agregar(registros, folio, monto)
            print("Gasto guardado")

        elif opcion == "2":
            print("Total gastado:", total_gastos(registros))
        elif opcion == "3":
            print("Su promedio de gastos es:", promedio_gastos(registros))
        elif opcion == "4":
            print("Su mayor gasto fue:", mayor_gastos(registros))
        elif opcion == "5":
            print("Su menor gasto fue:", menor_gastos(registros))
        elif opcion == "6":
            if confirmar("Seguro que quieres borrar todo? (si/no): "):
                registros.clear()
                print("Datos borrados con exito")           
            else:
                print("Los datos no se borraron")
        elif opcion == "7":
            print("--- Calculadora de ahorro ---")
            print("Comparo lo que ahorras por semana con lo que necesitas para llegar a tu meta.")
            calculadora_ahorro(registros)
else:
    print("Acepte los terminos para ejecutar el programa")                