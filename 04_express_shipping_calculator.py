#CALCULADORA DE ENVIO EXPRESS
#Entrada de usuario
guess_name = str(input("What is your name?"))
weight_package_kg = int(input("what is the weight of the package?"))
distancia_de_envio_en_kilometro = int(input("Cual es la distancia del envio de envio en kilometro?"))
is_vip = input("Is vip?") == "si"
contenido_fragil = input("¿el contenido es fragil?")  == "si"
#Regla de negocio
if weight_package_kg <=0 or distancia_de_envio_en_kilometro <=0:
    print("Hay un error señor, no podra continuar")
else:
    costo_total = 10.50
#Cargo por peso
    if weight_package_kg > 5:
        costo_total += (weight_package_kg -5) * 2.25
#Cargo por distancia
    if distancia_de_envio_en_kilometro > 100:
        costo_total += 15.00
    elif distancia_de_envio_en_kilometro >= 50:
        costo_total += 8.00
#Recargo por fragilidad
    if contenido_fragil:
        costo_total = costo_total * 0.15 + costo_total
#Descuento Vip
    if is_vip  and weight_package_kg <= 10:
        costo_total -= 5.00
        if costo_total < 0:
            costo_total = 0.0
#Estado del envio
    if (is_vip or distancia_de_envio_en_kilometro < 50) and not (contenido_fragil and weight_package_kg > 15):
        estado = "Entrada Express"
    else:
        estado = "Revision Manual"
#Salida esperada
    print(f"Todo fue un exito aqui estan las informaciones; El nombre del cliente: {guess_name}, tipo de dato: {type(costo_total)}, costo total a pagado: {costo_total:.2f} y El estado de envio: {estado}")
    