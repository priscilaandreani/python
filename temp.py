# fahrenheit = 78
# celsius = ( fahrenheit - 32) * 5.0/9.0
# print(fahrenheit, "graus Fahrenheit equivalem a", celsius, "graus Celsius.")

fahrenheit = input("Digite a temperatura em Fahrenheit: ")
celsius = (float(fahrenheit) - 32) * 5.0/9.0
print(fahrenheit, "graus Fahrenheit equivalem a", celsius, "graus Celsius.")

# input sempre retorna uma string, por isso é necessário converter a entrada para um número usando float() ou int() antes de realizar cálculos.
