producto_conchas = "conchas"
producto_elotes = "pan de elote"
valorconchas = 12.50
valorpanelote = 15.00

nombre_de_pan1 = input("Ingrese el nombre del primer producto:")
nombre_de_pan2 = input("Ingrese el nombre del segundo producto:")
cantidad = int(input("Ingrese el número de pan que desea comprar del " + nombre_de_pan1 + ":"))
cantidad2 = int(input("Ingrese el número de pan que desea comprar del " + nombre_de_pan2 + ":"))
total = cantidad * valorconchas
total2 = cantidad2 * valorpanelote
total3 = total + total2

print ("El total a pagar por", cantidad,"unidades de", nombre_de_pan1, "es de:", total)
print ("El total a pagar por", cantidad2,"unidades de", nombre_de_pan2, "es de:", total2)
print("El total a pagar por todo es de:", total3)