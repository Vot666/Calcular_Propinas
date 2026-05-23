print("===Calculadora de propinas===")
print("Total de la cuenta")
total = int(input(">> "))
print("Cuanto de porcentaje desea dejar de propia (Solo escriba el numero)")
porcentaje = float(input(">> "))
propina = total * (porcentaje/100)
total_pagar = total + propina
print(f"La propina sera: {propina}")
print(f"El total a pagar sera: {total_pagar}")