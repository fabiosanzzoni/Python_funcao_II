def maior_numero(numero1, numero2, numero3):

    if numero1 >= numero2 and numero1 >= numero3:
        return numero1
    if numero2 >= numero1 and numero2 >= numero3:
        return numero2
    if numero3 >= numero2 and numero3 >= numero1:
        return numero3

numero1_input = int(input("Digite o número1  "))
numero2_input = int(input("Digite o número2  "))
numero3_input = int(input("Digite o número3  "))

print(maior_numero(numero1_input, numero2_input, numero3_input))