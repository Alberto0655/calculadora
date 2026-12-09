from calculator import sumar, restar, multiplicar, dividir

def main():
    print("=== CALCULADORA PYTHON ===")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")

    opcion = input("Selecciona una operación: ")

    try:
        a = float(input("Ingresa el primer número: "))
        b = float(input("Ingresa el segundo número: "))

        if opcion == "1":
            resultado = sumar(a, b)
        elif opcion == "2":
            resultado = restar(a, b)
        elif opcion == "3":
            resultado = multiplicar(a, b)
        elif opcion == "4":
            resultado = dividir(a, b)
        else:
            print("Opción no válida")
            return

        print("Resultado:", resultado)

    except ValueError as error:
        print("Error:", error)

if __name__ == "__main__":
    main()