import pyfiglet
from pyfiglet import figlet_format

try:
    while numero != 0:
        numero = int(input("Introduce un número:"))
        if numero != 0:
            print(figlet_format)
        else: 
            print(figlet_format("Finalizado"))
except ValueError:
    print ("Debes introducir un número válido (tiene que ser entero)")
