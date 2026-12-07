def pedir_numero(mensaje):
    while True:
        try:
            texto = input(mensaje).strip().lower()
            if texto in ["inf", "nan"]:
                print("Proporcione una cantidad adecuada")
                continue
            numero = float(texto)
            if numero <= 0:
                print("No se puede llevar a cabo este procedimiento, ponga uno correcto")
                continue     
            return numero                    
        except ValueError:
            print("Eso no es una cantidad")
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
if not avisos_privacidad():
    print("Sin la aceptacion no puedo continuar")


monto = pedir_numero("Monto del gasto: ")
print("Registraste:", monto)